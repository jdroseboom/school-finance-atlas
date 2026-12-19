import fs from 'node:fs';
export function body(file){
  let h = fs.readFileSync(file,'utf8');
  h = h.slice(h.indexOf('<body'));
  h = h.replace(/<body[^>]*>/,'').replace(/<\/body>[\s\S]*$/,'');
  h = h.replace(/ data-astro-[a-z-]+="[^"]*"/g,'').replace(/<script[\s\S]*?<\/script>/g,'').replace(/<astro-dev-toolbar[\s\S]*?<\/astro-dev-toolbar>/g,'');
  return h;
}
