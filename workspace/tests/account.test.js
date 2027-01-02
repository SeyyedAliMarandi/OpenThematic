const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
test('Google profile, name change, logout and return to guest with simulated identity',async()=>{
 const E=(tag,textContent='')=>({tag,textContent,children:[],append(...xs){this.children.push(...xs)},replaceChildren(...xs){this.children=xs},setAttribute(){},addEventListener(){},showModal(){this.open=true},close(){this.open=false}});
 const nodes={},$=id=>nodes[id]??=E(id),append=(e,...xs)=>{e.append(...xs);return e};
 let listener,exits=0;
 const user={displayName:'Test',email:'fiction@example.invalid',emailVerified:true};
 const sdk={initializeAuth:()=>({}),onAuthStateChanged:(a,f)=>listener=f,GoogleAuthProvider:class{setCustomParameters(x){assert.equal(x.prompt,'select_account')}},
  signInWithPopup:async()=>{listener(user);return {user}},updateProfile:async(u,x)=>Object.assign(u,x),signOut:async()=>{exits++;listener(null)}};
 const src=fs.readFileSync(require.resolve('../src/account.js'),'utf8').replace("import(address+'firebase-app.js')","{initializeApp:()=>({})}").replace("import(address+'firebase-auth.js')","fake");
 const dialog=$('#user-dialog'),lookup=(e,label)=>e.tag!=='h2'&&e.textContent===label?e:e.children.map(c=>lookup(c,label)).find(Boolean);
 let input;
 vm.runInNewContext(src,{fake:sdk,E,$,append,iconText:(e,s)=>e.textContent=s,field:(k,v)=>({box:E('label'),input:input={value:v}}),status(){},btn:(s,onclick)=>({...E('btn',s),onclick}),L:(fa,en)=>en,lang:'en',MutationObserver:class{observe(){}},document:{documentElement:{}}});
 const main=$('#user-account'),exit=$('#logout');
 assert.equal(exit.hidden,true);main.onclick();await new Promise(r=>setImmediate(r));
 await lookup(dialog,'Continue with Google').onclick();
 assert.equal(main.textContent,'My profile');assert.equal(exit.hidden,false);assert.ok(lookup(dialog,user.email));
 input.value='Example';await lookup(dialog,'Save name').onclick();assert.equal(user.displayName,'Example');
 exit.onclick();await lookup(dialog,'Sign out').onclick();assert.equal(exits,1);assert.equal(dialog.open,false);
 assert.equal(exit.hidden,true);assert.equal(main.textContent,'Google sign-in');assert.equal(dialog.children.length,0);
});
