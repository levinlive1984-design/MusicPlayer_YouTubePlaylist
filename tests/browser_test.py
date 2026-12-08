"""Chromium UI regression using a simulated YouTube API (no real audio)."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
mock='''window.YT={PlayerState:{PLAYING:1,PAUSED:2,ENDED:0},Player:function(target,o){
this.state=-1;this.id='';this.ids=['CmakzijsMVM','IsyK6YJvvmo','u7La1XWubp8',...Array.from({length:196},(_,i)=>'mock'+String(i).padStart(7,'0'))];
this.getPlaylist=()=>this.ids;this.cuePlaylist=()=>{};this.getPlayerState=()=>this.state;this.getCurrentTime=()=>12;this.getDuration=()=>210;this.setVolume=()=>{};this.seekTo=()=>{};
this.change=(s)=>{this.state=s;o.events.onStateChange?.({data:s})};this.loadVideoById=(id)=>{this.id=id;this.change(1)};this.cueVideoById=(id)=>{this.id=id;this.change(2)};this.playVideo=()=>this.change(1);this.pauseVideo=()=>this.change(2);this.stopVideo=()=>this.change(0);this.destroy=()=>{};
setTimeout(()=>o.events.onReady?.({target:this}),5);}};'''
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1115,'height':644}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));
 page.route('https://www.youtube.com/oembed?**',lambda r:r.fulfill(status=404,body='{}',headers={'access-control-allow-origin':'*'}))
 page.route('https://img.youtube.com/**',lambda r:r.fulfill(content_type='image/svg+xml',body='<svg xmlns="http://www.w3.org/2000/svg" width="120" height="90"><rect width="120" height="90" fill="#334b60"/><path d="M48 25L85 45 48 65Z" fill="#e9edef"/></svg>'))
 dbmock="""const testTracks=[],testPlaylists=[],testPrefs={},testState={};Object.assign(DB,{open:async()=>{},getAllTracks:async()=>structuredClone(testTracks),getAllPlaylists:async()=>structuredClone(testPlaylists),addTrackMeta:async t=>{const id=testTracks.length+1;testTracks.push({...t,id});return id},updateTrackMeta:async t=>{testTracks[t.id-1]=structuredClone(t)},addPlaylist:async p=>{const id=testPlaylists.length+1;testPlaylists.push({...p,id});return id},updatePlaylist:async p=>{testPlaylists[p.id-1]=structuredClone(p)},getPref:async k=>testPrefs[k]??null,savePref:async(k,v)=>testPrefs[k]=v,getState:async k=>testState[k]??null,saveState:async(k,v)=>testState[k]=v});window.fetch=async()=>({ok:false});"""
 html=(root/'index.html').read_text().replace('(async function App() {',mock+'\n'+dbmock+'\n(async function App() {',1)
 page.set_content(html); page.wait_for_function('window.__truckPlayerReady===true'); page.locator('#btn-add-yt-welcome').click(); page.locator('#prompt-input').fill('https://youtube.com/playlist?list=PLq79Dm7z59pl4cgbHkTphDuhqu5HcxSsn'); page.locator('#prompt-confirm').click();page.wait_for_function('Library.getAll().length===199 && Player.isPlaying()',timeout=20000);page.wait_for_timeout(400)
 assert page.locator('.track-item').count()==199; assert page.locator('#mini-player').is_visible(); assert page.locator('.pl-detail-name').is_visible(); print('PASS 199-song mock import, playlist rows, mini player')
 if len(sys.argv)>1: page.screenshot(path=sys.argv[1]);
 before=page.evaluate('Player.getCurrentTrack().videoId'); page.locator('#mini-next').click();page.wait_for_function('(id)=>Player.getCurrentTrack().videoId!==id',arg=before); page.locator('#mini-play').click();assert not page.evaluate('Player.isPlaying()');page.locator('#mini-play').click();assert page.evaluate('Player.isPlaying()');print('PASS next / pause / resume')
 page.locator('#truck-card-close').click();assert page.evaluate('Player.isPlaying()');page.locator('#truck-audio-launch').click();assert page.evaluate('Player.isPlaying()'); print('PASS close/reopen preserves playback state (simulated)')
 page.locator('.lib-tab[data-tab="songs"]').click();page.locator('#search-input').fill('CmakzijsMVM');assert page.locator('.track-item').count()==1;page.locator('#search-input').fill('');assert page.locator('.track-item').count()==199;print('PASS search/filter')
 page.evaluate('Library.loadFromDB()');assert page.evaluate('Library.getAll().length')==199;print('PASS library re-read from simulated storage')
 page.locator('.lib-tab[data-tab="playlists"]').click();page.locator('.playlist-item').first.click();
 for w,h in [(390,844),(768,600),(1115,644),(1440,900)]:
  page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(250);box=page.locator('#truck-card-window').bounding_box();assert box['x']>=-1 and box['y']>=-1 and box['x']+box['width']<=w+1 and box['y']+box['height']<=h+1;assert page.locator('.pl-detail-actions').bounding_box()['x']+page.locator('.pl-detail-actions').bounding_box()['width']<=w;print(f'PASS responsive {w}x{h}')
  if w==390 and len(sys.argv)>2:page.screenshot(path=sys.argv[2]);
 assert not errors,errors; print('PASS no page errors');b.close()

