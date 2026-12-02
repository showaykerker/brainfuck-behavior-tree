function generate(N=31){
 if(!Number.isInteger(N)||N<1||N>127||((N+1)&N))throw Error("N must be 2^k-1, <=127");
 let p=0,s="",n=0;
 const a=()=>n++,go=i=>{s+=(i>p?">":"<").repeat(Math.abs(i-p));p=i;},emit=(i,x)=>{go(i);s+=x;},clear=i=>emit(i,"[-]"),set=(i,v)=>{clear(i);emit(i,"+".repeat(v));};
 const q=a(),t=a(),z=a();
 const copy=(x,y)=>{clear(y);clear(t);emit(x,"[");emit(x,"-");emit(y,"+");emit(t,"+");emit(x,"]");emit(t,"[");emit(t,"-");emit(x,"+");emit(t,"]");};
 const once=(i,f)=>{emit(i,"[");clear(i);f();go(i);s+="]";};
 const eq=(x,v,f)=>{let flag=a();copy(x,q);emit(q,"-".repeat(v));set(flag,1);once(q,()=>clear(flag));once(flag,f);};
 const nodes=Array.from({length:N},()=>({kind:a(),arg:a(),state:a(),out:a(),active:a(),phase:a(),gate:a()}));
 const bb=Array.from({length:4},a),ticks=a(),loop=a(),out=a(),input=a();
 for(const x of nodes){emit(x.kind,",");emit(x.arg,",");}
 emit(ticks,",");
 emit(ticks,"[");emit(ticks,"-");
 for(const b of bb){emit(input,",");eq(input,0,()=>clear(b));eq(input,1,()=>set(b,1));}
 set(loop,1);set(nodes[0].active,1);
 emit(loop,"[");
 for(let i=0;i<N;i++){
  const x=nodes[i],l=nodes[2*i+1],r=nodes[2*i+2];
  const finish=()=>{set(out,i+1);emit(out,".");emit(x.out,".");clear(x.phase);if(i===0)clear(loop);else set(nodes[(i-1)>>1].active,1);};
  once(x.active,()=>{
   copy(x.phase,x.gate);
   eq(x.gate,0,()=>{
    set(x.out,2);
    if(l)for(const kind of [1,2])eq(x.kind,kind,()=>{set(x.phase,1);set(l.active,1);});
    eq(x.kind,3,()=>{for(let j=0;j<4;j++)eq(x.arg,j,()=>{eq(bb[j],1,()=>set(x.out,1));});});
    eq(x.kind,4,()=>{set(x.out,3);eq(x.state,0,()=>copy(x.arg,x.state));emit(x.state,"-");eq(x.state,0,()=>set(x.out,1));});
    eq(x.kind,5,()=>{for(let j=0;j<4;j++)eq(x.arg,j,()=>{set(bb[j],1);set(x.out,1);});});
    eq(x.kind,7,()=>set(x.out,1));
    eq(x.kind,8,()=>{for(let j=0;j<4;j++)eq(x.arg,j,()=>{clear(bb[j]);set(x.out,1);});});
    eq(x.phase,0,finish);
   });
   if(l){
    eq(x.gate,1,()=>{
     copy(l.out,x.out);
     eq(x.kind,1,()=>eq(x.out,1,()=>{set(x.phase,2);set(r.active,1);}));
     eq(x.kind,2,()=>eq(x.out,2,()=>{set(x.phase,2);set(r.active,1);}));
     eq(x.phase,1,finish);
    });
    eq(x.gate,2,()=>{copy(r.out,x.out);finish();});
   }
  });
 }
 go(loop);s+="]";
 clear(out);emit(out,".");for(const b of bb)emit(b,".");go(ticks);s+="]";
 return s;
}
if(require.main===module)process.stdout.write(generate()+'\n');
module.exports=generate;
