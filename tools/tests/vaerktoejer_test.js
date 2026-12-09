// Browsertest af de tre værktøjer (mobil og desktop). Kør: python3 tools/build_vaerktoejer.py && node tools/tests/vaerktoejer_test.js vaerktoejer/build
const { chromium } = require('playwright');
const fs = require('fs');
const dir = process.argv[2];
function page(slug){ return '<!doctype html><html lang="da"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><body>'+fs.readFileSync(dir+'/'+slug+'.html','utf8')+'</body></html>'; }
let fails = 0; const ok=(c,m)=>{ console.log((c?'OK  ':'FEJL')+' '+m); if(!c) fails++; };
(async () => {
  const b = await chromium.launch();
  for (const vp of [{width:390,height:844},{width:1280,height:900}]) {
    const p = await b.newPage({viewport: vp}); const errs=[]; p.on('pageerror', e=>errs.push(e.message));
    const tag = vp.width<500?'[mobil]':'[desktop]';
    // Udstyrs-finder
    await p.setContent(page('udstyrs-finder'));
    await p.click('#bgv-finder button'); ok((await p.textContent('#bgv-finder-resultat')).includes('Svar også på spørgsmål 1, 2, 3, 4'), tag+' finder: tomme svar giver fejl');
    const f = await p.evaluate(()=>{const A=window.BGV_FINDER.anbefal, out={}; for(const d of ['sort','maelk','begge'])for(const k of ['faa','mellem','mange'])for(const t of ['kort','hygge'])for(const bu of ['lav','mellem','hoej']){const r=A({drik:d,kopper:k,tid:t,budget:bu}); out[[d,k,t,bu].join('/')]=r;} return out;});
    ok(Object.values(f).every(r=>r.hoved.length>0), tag+' finder: alle 54 kombinationer giver et forslag');
    ok(f['sort/faa/kort/lav'].hoved[0]==='aeropress' && f['maelk/mellem/hygge/hoej'].hoved.join()==='espressomaskine,espressokvaern' && f['maelk/faa/kort/lav'].hoved[0]==='mokkakande', tag+' finder: stikprøver');
    for (const n of ['sort','faa','hygge','mellem']) await p.check(`input[value="${n}"] >> nth=0`).catch(()=>{});
    await p.check('input[name=drik][value=sort]'); await p.check('input[name=kopper][value=faa]'); await p.check('input[name=tid][value=hygge]'); await p.check('input[name=budget][value=mellem]');
    await p.click('#bgv-finder button');
    const links = await p.$$eval('#bgv-finder-resultat a', as=>as.map(a=>[a.getAttribute('href'),a.rel]));
    ok(links.some(l=>l[0]==='/go/kitchenone-pour-over/' && l[1].includes('sponsored')), tag+' finder: viser pour over med sponsored-link');
    await p.screenshot({path:require('os').tmpdir()+`/finder-${vp.width}.png`, fullPage:true});
    // Beregner
    await p.setContent(page('kaffe-beregner'));
    ok(await p.inputValue('input[name=boenner_kr_pr_kg]')==='230', tag+' beregner: standardværdier udfyldt');
    await p.click('#bgv-beregner button');
    const t = await p.textContent('#bgv-beregner-resultat');
    ok(t.includes('2,76 kr.') && t.includes('40,00 kr.'), tag+' beregner: 230 kr/kg × 12 g = 2,76 kr; café 40 kr');
    await p.fill('input[name=maskine_kr]','3000'); await p.click('#bgv-beregner button');
    const r = await p.evaluate(()=>window.BGV_BEREGNER.beregn({kopper_pr_dag:2,gram_pr_kop:12,maelk_andel:0,maelk_kr_pr_kop:1.5,boenner_kr_pr_kg:230,supermarked_kr_pr_kg:120,kapsel_kr_pr_stk:4,cafe_kr_pr_kop:40,maskine_kr:3000,i_dag:'cafe'}));
    ok(r.tilbage_dage===Math.ceil(3000/(80-5.52)) && (await p.textContent('#bgv-beregner-resultat')).includes('41 dage'), tag+' beregner: tilbagebetaling 41 dage');
    await p.fill('input[name=gram_pr_kop]','-3'); await p.click('#bgv-beregner button');
    ok((await p.textContent('#bgv-beregner-resultat')).includes('Skriv et tal'), tag+' beregner: negativt tal afvises');
    await p.fill('input[name=gram_pr_kop]','12'); await p.click('#bgv-beregner button');
    await p.screenshot({path:require('os').tmpdir()+`/beregner-${vp.width}.png`, fullPage:true});
    // Abonnement
    await p.setContent(page('abonnement-sammenligner'));
    ok(await p.$$eval('#bgv-abo-resultat tbody tr', r=>r.length)===3, tag+' abo: 3 abonnementer vist fra start');
    ok((await p.textContent('#bgv-abo-resultat tbody tr:first-child th'))==='Freehand Coffee Club', tag+' abo: billigst pr. kg først');
    await p.selectOption('select[name=ristning]','moerk'); ok(await p.$$eval('#bgv-abo-resultat tbody tr', r=>r.length)===1, tag+' abo: filter mørk ristning');
    await p.selectOption('select[name=ristning]',''); await p.fill('input[name=maks]','300'); ok(await p.$$eval('#bgv-abo-resultat tbody tr', r=>r.length)===2, tag+' abo: maks 300 kr/kg (uoplyst pris bliver)');
    await p.selectOption('select[name=interval]','2'); await p.selectOption('select[name=form]','formalet'); ok((await p.textContent('#bgv-abo-resultat')).includes('Ingen abonnementer'), tag+' abo: tomt resultat forklares');
    await p.selectOption('select[name=interval]',''); await p.selectOption('select[name=form]',''); await p.fill('input[name=maks]','');
    const ow = await p.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth);
    ok(!ow, tag+' abo: ingen vandret scroll på siden');
    await p.screenshot({path:require('os').tmpdir()+`/abo-${vp.width}.png`, fullPage:true});
    ok(errs.length===0, tag+' ingen JavaScript-fejl '+errs.join('; '));
    await p.close();
  }
  await b.close(); console.log(fails? fails+' fejl':'Alle tests bestået'); process.exit(fails?1:0);
})();
