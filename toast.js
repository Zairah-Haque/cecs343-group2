document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-toast]").forEach((toast) => {
    let removalTimer;
    const dismiss = () => {
      if (toast.classList.contains("toast-leaving")) return;
      toast.classList.add("toast-leaving");
      window.setTimeout(() => toast.remove(), 250);
    };

    removalTimer = window.setTimeout(dismiss, 3200);
    toast.querySelector("[data-toast-dismiss]")?.addEventListener("click", () => {
      window.clearTimeout(removalTimer);
      dismiss();
    });
  });
});
