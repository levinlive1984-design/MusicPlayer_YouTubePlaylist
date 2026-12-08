const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const read=f=>fs.readFileSync(path.join(__dirname,'..',f),'utf8');
test('YouTube API failure clears cached promise and allows retry',async()=>{const s=read('index.html');const code=s.slice(s.indexOf('let ytApiReady'),s.indexOf('// SECTION 5:'));let tags=[];const ctx={document:{createElement:()=>({remove(){}}),head:{appendChild:t=>tags.push(t)}},setTimeout,clearTimeout};ctx.window=ctx;vm.createContext(ctx);vm.runInContext(code,ctx);const promise=ctx.loadYouTubeAPI();assert.equal(typeof tags[0].onerror,'function');tags[0].onerror();await assert.rejects(promise);const again=ctx.loadYouTubeAPI();assert.equal(tags.length,2);ctx.YT={Player:function(){}};ctx.onYouTubeIframeAPIReady();await again;});

function playerHarness(){
 const html=read('index.html');let code=html.slice(html.indexOf('let ytApiReady'),html.indexOf('// SECTION 6:'));
 const timers=new Map(),tags=[],players=[],tracks=[],parent={appendChild(){}},audio={paused:true,addEventListener(){},pause(){this.paused=true},removeAttribute(){},play(){this.paused=false;return Promise.resolve()}};let id=0;
 const ctx={document:{getElementById:n=>n==='audio'?audio:n==='np-yt-container'?parent:{},createElement:()=>({remove(){}}),head:{appendChild:t=>tags.push(t)},addEventListener(){}},navigator:{},location:{origin:'http://test'},setTimeout:(fn,ms)=>{timers.set(++id,{fn,ms});return id},clearTimeout:i=>timers.delete(i),setInterval:()=>++id,clearInterval(){},console,URL:{revokeObjectURL(){}},Queue:{getState:()=>({repeatMode:'off'}),next:()=>null},DB:{},Library:{getAll:()=>tracks}};ctx.window=ctx;vm.createContext(ctx);vm.runInContext(code+'\nglobalThis.testPlayer=Player;',ctx);
 function readyApi(){ctx.YT={PlayerState:{PLAYING:1,PAUSED:2,ENDED:0},Player:function(target,options){this.events=options.events;this.loaded=[];this.state=-1;this.setVolume=()=>{};this.loadVideoById=v=>{this.loaded.push(v);this.state=-1};this.cueVideoById=this.loadVideoById;this.getPlayerState=()=>this.state;this.getCurrentTime=()=>0;this.getDuration=()=>0;this.playVideo=()=>{};this.pauseVideo=()=>{this.state=2;this.events.onStateChange({data:2})};this.destroy=()=>{this.destroyed=true};players.push(this)}};ctx.onYouTubeIframeAPIReady?.();}
 const flush=async()=>{for(let i=0;i<12;i++)await Promise.resolve()};
 const expire=ms=>{const e=[...timers].find(([,v])=>v.ms===ms);assert.ok(e,`timer ${ms} exists`);timers.delete(e[0]);e[1].fn()};
 return {ctx,player:ctx.testPlayer,players,tags,timers,readyApi,flush,expire};
}
const track=(id)=>({id,videoId:id,source:'youtube',title:id});
test('API timeout, ready timeout, and manual retry recover without reloading card',async()=>{
 const h=playerHarness(),p=h.player,errors=[],waves=[];p.on('error',e=>errors.push(e));p.on('youtubeplayback',v=>waves.push(v));
 const first=p.playTrack(track('one'));h.expire(12000);await first;assert.equal(errors.length,1);assert.equal(p.isPlaying(),false);
 const second=p.play();h.readyApi();await h.flush();assert.equal(h.players.length,1);h.expire(12000);await second;assert.equal(h.players[0].destroyed,true);assert.equal(errors.length,2);
 const third=p.play();await h.flush();assert.equal(h.players.length,2);const yt=h.players[1];yt.events.onReady();await third;assert.deepEqual(yt.loaded,['one']);h.expire(15000);assert.equal(errors.length,3);assert.equal(waves.at(-1),false);
 await p.play();assert.deepEqual(yt.loaded,['one','one']);yt.state=1;yt.events.onStateChange({data:1});assert.equal(waves.at(-1),true);assert.equal(p.isPlaying(),true);p.pause();assert.equal(waves.at(-1),false);
});
test('rapid track changes only load latest request; failed track can be retried or replaced',async()=>{
 const h=playerHarness(),p=h.player;const a=p.playTrack(track('A')),b=p.playTrack(track('B'));h.readyApi();await h.flush();assert.equal(h.players.length,1);const yt=h.players[0];yt.events.onReady();await Promise.all([a,b]);assert.deepEqual(yt.loaded,['B']);yt.events.onError({data:150});assert.equal(p.isPlaying(),false);await p.playTrack(track('C'));assert.deepEqual(yt.loaded,['B','C']);yt.state=1;yt.events.onStateChange({data:1});assert.equal(p.isPlaying(),true);
});
