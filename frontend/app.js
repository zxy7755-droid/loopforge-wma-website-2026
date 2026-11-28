// Frontend wiring for the LoopForge x WMA full-stack SOP demo.
document.addEventListener('DOMContentLoaded', () => {
  const button = document.getElementById('check-health');
  const statusEl = document.getElementById('status');

  if (!button || !statusEl) return;

  button.addEventListener('click', async () => {
    button.disabled = true;
    statusEl.textContent = '正在检查服务状态…';
    try {
      const response = await fetch('/api/health');
      if (!response.ok) {
        throw new Error('HTTP ' + response.status);
      }
      const data = await response.json();
      const status = data && typeof data.status === 'string' ? data.status : '';
      if (status) {
        statusEl.textContent = '服务状态：' + status;
      } else {
        statusEl.textContent = '检查失败：接口未返回有效状态，请稍后重试';
      }
    } catch (err) {
      statusEl.textContent = '检查失败，请稍后重试';
    } finally {
      button.disabled = false;
    }
  });
});
