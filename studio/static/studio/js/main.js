document.addEventListener('DOMContentLoaded', function () {
    const lightbox = document.getElementById('lightbox');
    const lightboxImg = document.getElementById('lightbox-img');
    if (!lightbox) return;
    document.querySelectorAll('.lightbox-img').forEach(function (img) {
        img.addEventListener('click', function () {
            lightboxImg.src = img.src;
            lightbox.classList.add('open');
        });
    });
    lightbox.addEventListener('click', function () {
        lightbox.classList.remove('open');
    });
});


document.addEventListener('DOMContentLoaded', function () {
    const btn = document.getElementById('login-btn');
    if (!btn) return;
    const username = document.getElementById('login-username');
    const password = document.getElementById('login-password');
    const progress = document.getElementById('login-progress');

    function filledCount() {
        let count = 0;
        if (username.value.trim().length > 0) count++;
        if (password.value.length >= 8) count++;
        return count;
    }

    function update() {
        const count = filledCount();
        if (count === 0) progress.textContent = '0 / 2 · Fill the form. Until then, it runs.';
        if (count === 1) progress.textContent = "1 / 2 · It's getting tired...";
        if (count === 2) {
            progress.textContent = '2 / 2 · Fine. It stays put now.';
            btn.classList.add('ready');
            btn.style.transform = 'translate(0, 0)';
        } else {
            btn.classList.remove('ready');
        }
    }

    username.addEventListener('input', update);
    password.addEventListener('input', update);

    btn.addEventListener('mouseenter', function () {
        if (filledCount() < 2) {
            const x = Math.random() * 200 - 100;
            const y = Math.random() * 70 - 35;
            btn.style.transform = 'translate(' + x + 'px, ' + y + 'px)';
        }
    });
});

document.addEventListener('DOMContentLoaded', function () {
    const items = document.querySelectorAll('.reveal');
    if (!items.length) return;
    const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.12 });
    items.forEach(function (item) { observer.observe(item); });
});