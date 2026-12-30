const courseLanding = document.querySelector('.course-landing');
const consultation = courseLanding.querySelector('#wechat-consultation');

if (typeof consultation.showModal === 'function') {
  for (const link of courseLanding.querySelectorAll('a[href="#wechat-consultation"]')) {
    link.setAttribute('aria-haspopup', 'dialog');
    link.setAttribute('aria-controls', consultation.id);
    link.addEventListener('click', (event) => {
      if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      consultation.showModal();
    });
  }
  consultation.addEventListener('click', (event) => {
    if (event.target !== consultation) return;
    const bounds = consultation.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX > bounds.right ||
        event.clientY < bounds.top || event.clientY > bounds.bottom) consultation.close();
  });
}

const copyButton = consultation.querySelector('#copy-contact');
const copyStatus = consultation.querySelector('#copy-status');
copyButton.style.display = 'inline-flex';
copyButton.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(consultation.querySelector('#wechat').textContent.trim());
    copyStatus.textContent = '已复制微信号';
  } catch {
    copyStatus.textContent = '请长按或选中微信号复制';
  }
});
consultation.addEventListener('close', () => { copyStatus.textContent = ''; });

function openCourseModule() {
  if (!/^#module-[1-8]$/.test(location.hash)) return;
  const module = document.getElementById(location.hash.slice(1));
  const details = module?.querySelector('details');
  if (details) details.open = true;
}
window.addEventListener('hashchange', openCourseModule);
openCourseModule();
