const $ = (id) => document.getElementById(id);
let active = false, count = 0, probeGeneration = 0;
const addLog = (message) => {
  const li = document.createElement('li');
  li.textContent = `${new Date().toLocaleTimeString('ja-JP', {hour12:false})}  ${message}`;
  $('logs').append(li);
  while ($('logs').children.length > 20) $('logs').firstElementChild.remove();
  $('logs').scrollTop = $('logs').scrollHeight;
};
const render = () => {
  document.body.dataset.active = String(active);
  $('mode').textContent = active ? 'DEMO ACTIVE' : 'STANDBY';
  $('hero-state').textContent = active ? 'Ghost is awake' : 'Ready to awaken';
  $('spectre').textContent = active ? 'SIMULATING' : 'DEMO IDLE';
  $('observe').textContent = active ? 'STOP DEMO' : 'START DEMO';
  $('event').disabled = !active;
  $('count').textContent = String(count);
};
$('observe').addEventListener('click', () => {active = !active;addLog(active ? 'Demo started; no page capture.' : 'Demo stopped.');render();});
$('event').addEventListener('click', () => {if (!active) return; count++;addLog('Synthetic event generated.');render();});
$('clear').addEventListener('click', () => {active=false;count=0;probeGeneration++;$('probe').disabled=false;$('nano').textContent='NOT CHECKED';$('logs').replaceChildren();addLog('Demo cleared; stopped.');render();});
$('probe').addEventListener('click', async () => {
  const generation = ++probeGeneration;
  $('probe').disabled=true;$('nano').textContent='CHECKING';
  try {
    const model = globalThis.LanguageModel;
    const value = typeof model?.availability === 'function' ? await model.availability() : 'unsupported';
    if (generation !== probeGeneration) return;
    const result = ['available','downloadable','downloading','unavailable','unsupported'].includes(value) ? value : 'unknown';
    $('nano').textContent = result.toUpperCase();addLog(`Local AI availability: ${result}. No inference requested.`);
  } catch { if(generation===probeGeneration){$('nano').textContent='CHECK FAILED';addLog('Local AI check failed; demo remains usable.');} }
  finally {if(generation===probeGeneration)$('probe').disabled=false;}
});
addLog('GHOST FLOW initialized. Simulation only.');render();
