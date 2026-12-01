const pengamat = new IntersectionObserver((daftar) => {
    daftar.forEach((e) => {
        if (e.isIntersecting) {
            e.target.classList.add('tampil');
            pengamat.unobserve(e.target);
        }
    });
}, { threshold: 0.15 });

document.querySelectorAll('.reveal').forEach((el) => {
    pengamat.observe(el);
});

if ('scrollRestoration' in history) {
    history.scrollRestoration = 'auto';
}

window.addEventListener('load', () => {
    if (!window.location.hash) {
        window.scrollTo(0, 0);
    }
});
