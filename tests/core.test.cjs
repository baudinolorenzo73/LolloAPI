const assert=require('node:assert/strict'),c=require('../core.js'),fs=require('fs');
const a=c.parseCatalog('### Weather\nAPI | Description | Auth | HTTPS | CORS\n| [Test](https://example.com) | Weather | No | Yes | Yes |\n### Other\n| [Ignore](https://example.org) | no header | No | Yes | Yes |');
assert.equal(a.length,1);assert.equal(a[0].auth,'No');assert.equal(a[0].category,'Weather');
assert.equal(c.safeUrl('javascript:alert(1)'),'');assert.equal(c.safeUrl('https://user:pass@example.org'),'');
assert.equal(c.repoName('https://github.com/HeyPuter/everything'),'HeyPuter/everything');assert.equal(c.repoName('https://evil.io/u/repo'),'');
assert.equal(c.filter(a,{status:'Da valutare'},{}).length,1);assert.equal(c.filter(a,{fav:true},{}).length,0);
const r=c.normRepo({name:'HeyPuter/everything'});const old={repos:[r],custom:[],meta:{}};let z=c.mergeBackup(old,{format:'LolloAPI',schema:1,repos:[r],custom:a,meta:{[r.id]:{favorite:true}}});assert.equal(z.repos.length,1);assert.equal(z.custom.length,1);assert.equal(z.meta[r.id].favorite,true);
const catalog=JSON.parse(fs.readFileSync(require('path').join(__dirname,'../data/catalog.json')));assert.ok(catalog.items.length>2000);assert.equal(new Set(catalog.items.map(x=>x.id)).size,catalog.items.length);
console.log('14 verifiche core superate');
