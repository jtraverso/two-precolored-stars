// Node.js 18+, no dependencies.
const fs=require('fs'),path=require('path');
function check(cert){
 const assert=(b,m)=>{if(!b)throw Error(m)},C=[0,1,2,3];
 const perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(p=>[x,...p])):[[]],P=perm(C),P3=perm([0,1,2]);
 const range=n=>Array.from({length:n},(_,i)=>i),sums=a=>a.reduce((x,y)=>x+y,0);
 // Independent S6 trace checker. The only input is the retained exclusion certificate.
 let s6=[];
 for(let rec of cert.profiles){
  let {t,p}=rec,n=6-p,sg=Array(3-p).fill(1).concat(Array(3).fill(-1),Array(t).fill(1),Array(t-p).fill(-1)),I=range(sg.length),cache=new Map;
  function key(s){let old=cache.get(s);if(old!==undefined)return old;let best=null;for(let r of P){let a=[...s].map(x=>r[+x]),v=a.slice(0,n).join("")+a.slice(n,n+t).sort().join("")+a.slice(n+t).sort().join("");if(best===null||v<best)best=v}cache.set(s,best);return best}
  function valid(s){return s.length===sg.length&&[...s].every(x=>"0123".includes(x))&&C.every(c=>sums([...s].map((v,i)=>+v===c?sg[i]:0))===0)&&key(s)===s}
  let T=new Set,E=new Set;
  // Build the target family by ordered virtual-edge labels and both original cycles.
  for(let z of ["012120","012201"])for(let m=0;m<4**(t-p);m++){
   let a=range(t-p).map(i=>String(m>>(2*i)&3)).join(""),s=key(z.slice(p)+z.slice(0,p)+a+a);
   T.add(s);if(new Set(s.slice(n,n+t)).size===t)E.add(s)
  }
  assert(T.size===rec.targets&&E.size===rec.initial_forbidden&&[...T].every(valid),"initial");
  function* pair(ids,s){if(!ids.length){yield [];return}let i=ids[0];for(let j of ids.slice(1)){if((sg[i]!==sg[j])!==(s[i]===s[j]))continue;for(let q of pair(ids.filter(k=>k!==i&&k!==j),s))yield [[i,j],...q]}}
  let steps=0,matchings=0,switches=0;
  for(let rd of rec.rounds){let N=new Set;for(let step of rd){let [s,ab]=step.split(":"),[a,b]=ab;assert(valid(s)&&a!==b&&"0123".includes(a)&&"0123".includes(b)&&!E.has(s)&&!N.has(s),"step "+step);
    for(let p of pair(I.filter(i=>s[i]===a||s[i]===b),s)){matchings++;let hit=false;for(let m=1;m<1<<p.length;m++){switches++;let w=[...s];p.forEach(([i,j],k)=>{if(m>>k&1){w[i]=w[i]===a?b:a;w[j]=w[j]===a?b:a}});if(E.has(key(w.join("")))){hit=true;break}}assert(hit,"invalid exclusion "+step)}N.add(s);steps++}
   for(let s of N)E.add(s)}
  assert([...T].every(s=>E.has(s))&&steps===rec.deleted,"closure");s6.push({t,p,targets:T.size,initial:rec.initial_forbidden,deletions:steps,pairings:matchings,switchAttempts:switches,remaining:0});
 }
 assert(s6.length===4&&new Set(s6.map(x=>x.t+","+x.p)).size===4&&s6.every(x=>[2,3].includes(x.t)&&[0,1].includes(x.p)),"profiles");
 function exactExample(name,A,L,R,wanted){
  const n=A.length,edges=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let h=0;h<A[i][j];h++)edges.push([i,j]);
  assert(n===A[0].length&&L.length===3&&R.length===3&&range(n).every(i=>sums(A[i])+L.filter(j=>i===j).length===4&&sums(A.map(a=>a[i]))+R.filter(j=>i===j).length===4),"degree");
  function connected(skip=-1){let seen=new Set([0]),q=[0];for(let i=0;i<q.length;i++){for(let [k,[x,y]] of edges.entries()){if(k===skip)continue;let v=q[i]===x?y+n:q[i]===y+n?x:-1;if(v>=0&&!seen.has(v)){seen.add(v);q.push(v)}}}return seen.size===2*n}
  assert(connected(),"connected");let bridges=edges.flatMap((_,i)=>connected(i)?[]:[i]);
  // Exhaust all labelled proper edge-colourings for each boundary permutation.
  let results=[];
  for(let pi of P3){let used=Array(2*n).fill(0),a=Array(edges.length).fill(-1);
   for(let i=0;i<3;i++){used[L[i]]|=1<<i;used[n+R[pi[i]]]|=1<<i}
   let nodes=0,leaves=0,witness=null;
   function search(k){nodes++;if(k===edges.length){leaves++;if(witness===null)witness=a.slice();return}let [x,y]=edges[k];y+=n;for(let c of C){let b=1<<c;if((used[x]|used[y])&b)continue;used[x]|=b;used[y]|=b;a[k]=c;search(k+1);used[x]^=b;used[y]^=b}}
   search(0);results.push({permutation:pi,realizable:leaves>0,numberOfLabelledColourings:leaves,witness,nodes})
  }
  assert(results.filter(r=>r.realizable).length===wanted,"sharp "+name);
  return {name,multiplicityMatrix:A,leftPorts:L,rightPorts:R,ordinaryEdges:edges,bridgeIndices:bridges,signatureCount:wanted,results}
 }
 let examples=[
  exactExample("four signatures, mixed 3+3 bridge",[[2,0],[1,2]],[0,0,1],[0,1,1],4),
  exactExample("five signatures, alternating single-double hexagon",[[1,2,0],[0,1,2],[2,0,1]],[0,1,2],[0,1,2],5),
  exactExample("six signatures, single ordinary edge",[[1]],[0,0,0],[0,0,0],6)
 ];
 assert(examples[1].bridgeIndices.length===0&&examples[1].results.find(r=>r.permutation.join()==="0,1,2").realizable===false,"five example");
 return {status:"PASS",scope:"Independent replay of R22 finite exclusions plus exhaustive exact validation of three explicit extremal examples; graph proofs and Lean separate",s6,examples}
}
console.log(JSON.stringify(check(JSON.parse(fs.readFileSync(path.join(__dirname,'s6-certificate.json'),'utf8'))),null,2));
