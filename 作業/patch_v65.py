import pathlib, sys
p = pathlib.Path.home()/"筋トレジム管理"/"kintore-app"/"index.html"
s = p.read_text(encoding="utf-8")
def rep(a,b):
    global s
    if s.count(a)!=1: sys.exit("一致数%d: %s"%(s.count(a),a[:50]))
    s=s.replace(a,b)
rep('weeks:4,version:11,','weeks:4,version:12,')
rep('var MAX_REPS=10;','var MAX_REPS=10;\nvar MIN_UP_TARGET=5,MAX_EXT_REPS=20; /* 増量後の目標がこれ未満なら、今の重さで回数を伸ばしてから増量（最大20回） */')
rep("""' max="'+MAX_REPS+'"'""","""' max="'+MAX_EXT_REPS+'"'""")
rep('''  var hit=!!up&&ds.length>=planned&&ds.every(function(x){return Number(x.r)>=up&&Number(x.w)===lw;});
  if(hit&&!deload){
    var assist=ASSIST.indexOf(name)>=0,nw=stepWeight(name,lw,assist?-1:1);
    if(nw!==lw){
      var bw=assist?latestBW():0,fl=assist?bw-lw:lw,tl=assist?bw-nw:nw,tg=null;
      if(fl>0&&tl>0) tg=epleyReps(fl,up,tl,up);
      return {w:nw,up:{from:lw,to:nw,reps:up,assist:assist,target:tg},last:last};
    }
  }''','''  var sameW=ds.length>=planned&&ds.every(function(x){return Number(x.w)===lw;});
  var minR=sameW?Math.min.apply(null,ds.map(function(x){return Number(x.r)||0;})):0;
  if(!!up&&sameW&&minR>=up&&!deload){
    var assist=ASSIST.indexOf(name)>=0,nw=stepWeight(name,lw,assist?-1:1);
    if(nw!==lw){
      var bw=assist?latestBW():0,fl=assist?bw-lw:lw,tl=assist?bw-nw:nw,tg=null;
      if(fl>0&&tl>0){
        /* 増量後の目標が5回未満になる段差なら、目標5回に届く回数まで今の重さで伸ばす */
        var need=up;while(need<=MAX_EXT_REPS&&epleyRaw(fl,need,tl)<MIN_UP_TARGET) need++;
        if(need<=MAX_EXT_REPS&&minR<need) return {w:lw,hold:{to:nw,need:need,from:up,assist:assist},last:last};
        tg=epleyReps(fl,minR,tl,up);
      }
      return {w:nw,up:{from:lw,to:nw,reps:minR,assist:assist,target:tg},last:last};
    }
  }''')
rep('''function epleyReps(fromLoad,fromReps,toLoad,cap){
  var t=Math.round(fromLoad/toLoad*(30+fromReps)-30)+1;
  return Math.max(1,Math.min(cap||MAX_REPS,t));
}''','''function epleyRaw(fromLoad,fromReps,toLoad){return Math.round(fromLoad/toLoad*(30+fromReps)-30)+1;}
function epleyReps(fromLoad,fromReps,toLoad,cap){
  return Math.max(1,Math.min(cap||MAX_REPS,epleyRaw(fromLoad,fromReps,toLoad)));
}''')
rep('''  if(sg.up&&sg.up.target) tr=sg.up.target+"-"+sg.up.reps;''','''  if(sg.up&&sg.up.target) tr=sg.up.target+"-"+(upperOf(tr)||sg.up.reps);
  if(sg.hold) tr=sg.hold.from+"-"+sg.hold.need;''')
rep('''  if(sg.up) e.up=sg.up;
}''','''  if(sg.up) e.up=sg.up;
  if(sg.hold) e.hold=sg.hold;
}''')
rep('''(e.up.target?"（目標"+e.up.target+"回〜）":"")+"</span>";''','''(e.up.target?"（目標"+e.up.target+"回〜）":"")+"</span>";
    if(e.hold) tgt+='<br><span class="upnote">→ 全セット'+e.hold.need+'回で'+e.hold.to+'kgへ'+(e.hold.assist?'軽減':'増量')+'</span>';''')
p.write_text(s,encoding="utf-8")
sw=p.parent/"sw.js"; t=sw.read_text(encoding="utf-8")
assert t.count('VERSION = "v64"')==1
sw.write_text(t.replace('VERSION = "v64"','VERSION = "v65"'),encoding="utf-8")
print("OK")
