'use strict';

// This is an exact evaluation of a function, not a learned model or dataset.
const sigmoid = t => 1 / (1 + Math.exp(-t));
const score = document.querySelector('#score');
const mapX = t => 40 + (t + 6) / 12 * 330;
const mapY = p => 212 - p * 190;
const curve = Array.from({length:241}, (_,i) => {
  const t = -6 + i / 20;
  return `${i ? 'L' : 'M'}${mapX(t).toFixed(2)},${mapY(sigmoid(t)).toFixed(2)}`;
}).join(' ');
document.querySelector('#sigmoid-curve').setAttribute('d',curve);
function updateScore() {
  const t = Number(score.value), p = sigmoid(t);
  document.querySelector('#score-value').textContent = `${t >= 0 ? '+' : '−'}${Math.abs(t).toFixed(1)}`;
  document.querySelector('#probability').textContent = `${(100*p).toFixed(1)}%`;
  for (const id of ['score-point','score-halo']) {
    document.getElementById(id).setAttribute('cx',mapX(t));
    document.getElementById(id).setAttribute('cy',mapY(p));
  }
  const guide=document.querySelector('#score-guide');
  guide.setAttribute('x1',mapX(t)); guide.setAttribute('x2',mapX(t));
  guide.setAttribute('y1',mapY(p));
  score.setAttribute('aria-valuetext',`Score ${t.toFixed(1)}; probability ${(100*p).toFixed(1)} percent`);
}
score.addEventListener('input',updateScore); updateScore();

const dialog = document.querySelector('#case-dialog');
const content = document.querySelector('#case-content');
const cases = new Set(['logistic','least-squares','implicit']);
let activeCase = null;
let lastTrigger = null;
let previousHash = '';
const baseTitle = 'Jingchao Liu — Mathematics & AI';

function openCase(id, trigger, updateHash = true) {
  if(!cases.has(id)) return;
  if(!dialog.open) previousHash = location.hash.startsWith('#case-') ? '#work' : location.hash;
  activeCase = id;
  lastTrigger = trigger || null;
  content.replaceChildren(document.getElementById(`case-${id}`).content.cloneNode(true));
  document.querySelector('#copy-status').textContent='';
  document.querySelector('#dialog-kicker').textContent=`SELECTED WORK / ${String([...cases].indexOf(id)+1).padStart(2,'0')}`;
  document.title=`${content.querySelector('h2').textContent.replace(/\s+/g,' ').trim()} — Jingchao Liu`;
  if(!dialog.open) dialog.showModal();
  document.body.classList.add('case-open');
  dialog.scrollTop=0;
  if(updateHash) history.pushState({case:id},'',`#case-${id}`);
}
function closeCase() { if(dialog.open) dialog.close(); }
document.querySelectorAll('.case-open').forEach(button => button.addEventListener('click',()=>openCase(button.dataset.case,button)));
document.querySelector('.dialog-close').addEventListener('click',closeCase);
dialog.addEventListener('click',event=> {
  if(event.target!==dialog) return;
  const rect=dialog.getBoundingClientRect();
  if(event.clientX<rect.left || event.clientX>rect.right || event.clientY<rect.top || event.clientY>rect.bottom) closeCase();
});
dialog.addEventListener('close',()=> {
  document.body.classList.remove('case-open');
  document.title=baseTitle;
  if(location.hash===`#case-${activeCase}`) history.replaceState(null,'',previousHash||location.pathname+location.search);
  activeCase=null;
  if(lastTrigger) lastTrigger.focus({preventScroll:true});
});
function syncRoute() {
  const id = location.hash.replace(/^#case-/,'');
  if(location.hash.startsWith('#case-') && cases.has(id)) openCase(id,null,false);
  else if(dialog.open) dialog.close();
}
window.addEventListener('popstate',syncRoute);
window.addEventListener('hashchange',syncRoute);
syncRoute();

for(const id of ['print-brief','print-case']) document.getElementById(id).addEventListener('click',()=>window.print());
document.querySelector('#copy-case').addEventListener('click',async()=> {
  if(!activeCase) return;
  const url=new URL(location.href); url.hash=`case-${activeCase}`;
  const status=document.querySelector('#copy-status');
  try { await navigator.clipboard.writeText(url.href); status.textContent='Case link copied.'; }
  catch { status.textContent=`Case link: ${url.href}`; }
});
