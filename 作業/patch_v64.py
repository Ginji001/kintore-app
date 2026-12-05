import pathlib, sys
p = pathlib.Path.home()/"筋トレジム管理"/"kintore-app"/"index.html"
s = p.read_text(encoding="utf-8")
def rep(a,b):
    global s
    if s.count(a)!=1: sys.exit("一致数%d: %s"%(s.count(a),a[:50]))
    s=s.replace(a,b)
rep('weeks:4,version:10,','weeks:4,version:11,')
rep('["インクラインチェストプレス",32,"5-10",3]','["インクラインチェストプレス",32,"10",3]')
rep('["ヒップアブダクション",55,"5-10",3]','["ヒップアブダクション",55,"10",3]')
rep('''    if(nw!==lw) return {w:nw,up:{from:lw,to:nw,reps:up,assist:assist},last:last};''',
'''    if(nw!==lw){
      var bw=assist?latestBW():0,fl=assist?bw-lw:lw,tl=assist?bw-nw:nw,tg=null;
      if(fl>0&&tl>0) tg=epleyReps(fl,up,tl,up);
      return {w:nw,up:{from:lw,to:nw,reps:up,assist:assist,target:tg},last:last};
    }''')
rep('''function addSuggested(name,baseW,tr,ts,sameDow,deload){
  var sg=suggest(name,baseW,tr,ts,sameDow,deload);
  addEntry(name,sg.w,tr,ts);''',
'''/* Epley式：換算回数＝(元の負荷÷新しい負荷)×(30＋元の回数)−30。目標は四捨五入＋1回（上限を超えない） */
function epleyReps(fromLoad,fromReps,toLoad,cap){
  var t=Math.round(fromLoad/toLoad*(30+fromReps)-30)+1;
  return Math.max(1,Math.min(cap||MAX_REPS,t));
}
/* アシスト系の実負荷用：計測タブの最新の体重 */
function latestBW(){
  var d=docs.body&&docs.body.days;if(!d) return 0;
  var ks=Object.keys(d).sort().reverse();
  for(var i=0;i<ks.length;i++){var x=d[ks[i]];if(x&&!x.del&&x.m&&Number(x.m.w)>0) return Number(x.m.w);}
  return 0;
}
function addSuggested(name,baseW,tr,ts,sameDow,deload){
  var sg=suggest(name,baseW,tr,ts,sameDow,deload);
  if(sg.up&&sg.up.target) tr=sg.up.target+"-"+sg.up.reps;
  addEntry(name,sg.w,tr,ts);''')
rep('''e.up.from+"kg → "+e.up.to+"kgに"+(e.up.assist?"軽減":"増量")+"</span>";''',
'''e.up.from+"kg → "+e.up.to+"kgに"+(e.up.assist?"軽減":"増量")+(e.up.target?"（目標"+e.up.target+"回〜）":"")+"</span>";''')
p.write_text(s,encoding="utf-8")
sw=p.parent/"sw.js"; t=sw.read_text(encoding="utf-8")
assert t.count('VERSION = "v63"')==1
sw.write_text(t.replace('VERSION = "v63"','VERSION = "v64"'),encoding="utf-8")
print("OK")

# 追記：記録画面でも体重（計測）を読み込む（アシスト系の実負荷換算用）
s=p.read_text(encoding="utf-8")
a='.filter(function(k,i,a){return a.indexOf(k)===i;}).map(loadMonth));\n  else if(view==="parts")'
assert s.count(a)==1
s=s.replace(a,'.filter(function(k,i,a){return a.indexOf(k)===i;}).map(loadMonth)).concat([ensure("body",function(){return {days:{}};})]);\n  else if(view==="parts")')
p.write_text(s,encoding="utf-8");print("OK2")

# 追記：増量直後は回数欄の薄い表示をEpleyの目標回数にする
s=p.read_text(encoding="utf-8")
a='''placeholder="'+esc((e.tr||"").split("-").pop())+\''''
assert s.count(a)==1
s=s.replace(a,'''placeholder="'+esc(e.up&&e.up.target?e.up.target:(e.tr||"").split("-").pop())+\'''')
p.write_text(s,encoding="utf-8");print("OK3")
