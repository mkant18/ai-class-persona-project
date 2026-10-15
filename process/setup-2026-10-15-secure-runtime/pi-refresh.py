"""One supported native Pi OAuth refresh; only sanitized metadata may leave child."""
import json
import subprocess
from pathlib import Path
from scripts.chamber_gateway import OAuthGateway

package = Path.home() / '.pi/agent/install/releases/1.0.4/node_modules/@earendil-works/pi-coding-agent'
source = r'''
import {pathToFileURL} from 'node:url';
import {join} from 'node:path';
const packageDir = JSON.parse(await new Promise(resolve => {
 let s=''; process.stdin.setEncoding('utf8'); process.stdin.on('data', c => s+=c);
 process.stdin.on('end', () => resolve(s));
}));
try {
 const {ModelRuntime} = await import(pathToFileURL(join(packageDir,'dist/index.js')).href);
 const {AuthStorage} = await import(pathToFileURL(join(packageDir,'dist/core/auth-storage.js')).href);
 const credentials = AuthStorage.create();
 const stored = await credentials.read('openai-codex');
 if (stored?.type !== 'oauth' || typeof stored.expires !== 'number') throw Error();
 const runtime = await ModelRuntime.create({credentials,modelsPath:null,refreshOnCreate:false});
 // Supported public minimum-validity option invokes provider-native refresh under its store lock.
 const minimum = Math.max(300001,stored.expires-Date.now()+60000);
 const resolved = await runtime.getAuth('openai-codex', {minOAuthValidityMs:minimum,signal:AbortSignal.timeout(60000)});
 if (resolved?.source !== 'OAuth') throw Error();
 const after = await credentials.read('openai-codex');
 process.stdout.write(JSON.stringify({status:'refreshed',source:'OAuth',provider:'openai-codex',
  expiryAdvanced:after.expires>stored.expires,credentialsPrinted:false}));
} catch(error) {
 const text=String(error?.message||'').toLowerCase();
 process.stdout.write(JSON.stringify({status:'failed',name:String(error?.name||'Error').slice(0,60),
  categories:['401','403','expired','reused','invalid','refresh','oauth','token'].filter(w=>text.includes(w)),
  credentialsPrinted:false}));
 process.exitCode=2;
}
'''
result = subprocess.run(['node','--input-type=module','-e',source],input=json.dumps(str(package)),
                        capture_output=True,text=True,env=OAuthGateway._environment(),timeout=120)
print(result.stdout)
raise SystemExit(result.returncode)
