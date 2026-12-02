function generate(){
 let p=0,s="",n=0;
 const a=()=>n++, go=i=>{s+=(i>p?">":"<").repeat(Math.abs(i-p));p=i;}, emit=(i,x)=>{go(i);s+=x;}, clear=i=>emit(i,"[-]"), set=(i,v)=>{clear(i);emit(i,"+".repeat(v));};
 const copy=(x,y,t)=>{clear(y);clear(t);emit(x,"[");emit(x,"-");emit(y,"+");emit(t,"+");emit(x,"]");emit(t,"[");emit(t,"-");emit(x,"+");emit(t,"]");};
 const once=(i,f)=>{emit(i,"[");clear(i);f();go(i);s+="]";};
 const eq=(x,v,f)=>{let q=a(),t=a(),z=a();copy(x,q,t);emit(q,"-".repeat(v));set(z,1);once(q,()=>clear(z));once(z,f);};
 const N=7, nodes=Array.from({length:N},()=>({kind:a(),arg:a(),state:a(),out:a()})), bb=Array.from({length:4},a), ticks=a(), tmp=a(), out=a();
 for(const x of nodes){emit(x.kind,",");emit(x.arg,",");}
 emit(ticks,",");
 emit(ticks,"[");emit(ticks,"-");for(const b of bb)emit(b,",");
 function evalNode(i){const x=nodes[i];set(x.out,2);
  // 1 sequence, 2 fallback, 3 condition, 4 countdown action, 5 set blackboard true, 6 constant failure.
  for(const [kind,cont] of [[1,1],[2,2]]) if(2*i+2<N)eq(x.kind,kind,()=>{let l=2*i+1,r=l+1;evalNode(l);copy(nodes[l].out,x.out,tmp);eq(x.out,cont,()=>{evalNode(r);copy(nodes[r].out,x.out,tmp);});});
  eq(x.kind,3,()=>{for(let j=0;j<4;j++)eq(x.arg,j,()=>{eq(bb[j],1,()=>set(x.out,1));});});
  eq(x.kind,4,()=>{set(x.out,3);eq(x.state,0,()=>copy(x.arg,x.state,tmp));let zero=a(),t=a();copy(x.state,zero,t);once(zero,()=>emit(x.state,"-"));eq(x.state,0,()=>set(x.out,1));});
  eq(x.kind,5,()=>{for(let j=0;j<4;j++)eq(x.arg,j,()=>{set(bb[j],1);set(x.out,1);});});
  eq(x.kind,7,()=>set(x.out,1));
  set(out,i+1);emit(out,".");emit(x.out,".");
 }
 evalNode(0);clear(out);emit(out,".");for(const b of bb)emit(b,".");go(ticks);s+="]";
 return s;
}
if (require.main === module) process.stdout.write(generate() + '\n');
module.exports = generate;
