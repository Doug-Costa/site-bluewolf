document.addEventListener('DOMContentLoaded', () => {
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // 1. Sticky Header via CSS class (prevents double-padding jump)
    const header = document.getElementById('header');
    if (header) {
        const updateHeaderState = () => {
            header.classList.toggle('scrolled', window.scrollY > 40);
        };
        updateHeaderState();
        window.addEventListener('scroll', updateHeaderState, { passive: true });
    }

    // 2. Accessible Mobile Menu Toggle
    const menuToggle = document.getElementById('menu-toggle');
    const mobileNav = document.getElementById('mobile-nav');
    if (menuToggle && mobileNav) {
        const closeMenu = () => {
            menuToggle.setAttribute('aria-expanded', 'false');
            menuToggle.setAttribute('aria-label', 'Abrir menu de navegação');
            mobileNav.classList.remove('is-open');
            mobileNav.hidden = true;
        };

        const openMenu = () => {
            menuToggle.setAttribute('aria-expanded', 'true');
            menuToggle.setAttribute('aria-label', 'Fechar menu de navegação');
            mobileNav.hidden = false;
            mobileNav.classList.add('is-open');
        };

        menuToggle.addEventListener('click', () => {
            const isOpen = menuToggle.getAttribute('aria-expanded') === 'true';
            if (isOpen) {
                closeMenu();
            } else {
                openMenu();
            }
        });

        mobileNav.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', closeMenu);
        });

        document.addEventListener('keydown', (event) => {
            if (event.key === 'Escape' && menuToggle.getAttribute('aria-expanded') === 'true') {
                closeMenu();
                menuToggle.focus();
            }
        });
    }

    // 3. Below-the-fold Reveal Animations (progressive enhancement)
    const revealTargets = document.querySelectorAll('.fade-up');
    if (revealTargets.length > 0 && !prefersReducedMotion && 'IntersectionObserver' in window) {
        document.documentElement.classList.add('js-ready');

        const observer = new IntersectionObserver((entries, obs) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    obs.unobserve(entry.target);
                }
            });
        }, {
            root: null,
            rootMargin: '0px 0px -40px 0px',
            threshold: 0.1
        });

        revealTargets.forEach(el => observer.observe(el));
    } else {
        revealTargets.forEach(el => el.classList.add('visible'));
    }

    // 4. Conversion Event Tracking (GA4 ready)
    document.querySelectorAll('[data-track]').forEach(el => {
        el.addEventListener('click', () => {
            const eventName = el.getAttribute('data-track');
            const label = el.getAttribute('data-track-label') || el.textContent.trim();
            if (typeof window.gtag === 'function' && eventName) {
                window.gtag('event', eventName, {
                    event_category: 'conversao_local',
                    event_label: label,
                    page_path: window.location.pathname
                });
            }
        });
    });
});
