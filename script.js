document.addEventListener('DOMContentLoaded', () => {
    
    // 1. Sticky Header
    const header = document.getElementById('header');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            header.style.padding = '1rem 2rem';
            header.style.background = 'rgba(15, 15, 15, 0.95)';
            header.style.boxShadow = '0 4px 20px rgba(0, 0, 0, 0.5)';
        } else {
            header.style.padding = '1.5rem 2rem';
            header.style.background = 'rgba(15, 15, 15, 0.8)';
            header.style.boxShadow = 'none';
        }
    });

    // 2. Intersection Observer for Animations
    const observerOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.15
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                
                // If it's a container with stagger items, animate them
                if (entry.target.classList.contains('features-grid')) {
                    const items = entry.target.querySelectorAll('.stagger-item');
                    items.forEach((item, index) => {
                        setTimeout(() => {
                            item.classList.add('visible');
                        }, index * 200); // 0.2s delay
                    });
                }
                
                // Unobserve after animating once
                // observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Observe fade-up elements
    document.querySelectorAll('.fade-up').forEach(el => {
        observer.observe(el);
    });

    // Observe containers for stagger
    document.querySelectorAll('.features-grid').forEach(el => {
        observer.observe(el);
    });

    // 3. Smooth Scroll for Nav Links
    document.querySelectorAll('.nav-links a').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            const targetElement = document.querySelector(targetId);
            
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // 4. Parallax Effect for Showcase Section
    const showcase = document.querySelector('.showcase');
    window.addEventListener('scroll', () => {
        if (showcase) {
            const speed = 0.5;
            const rect = showcase.getBoundingClientRect();
            const offset = window.pageYOffset;
            
            // Only animate when visible
            if (rect.top < window.innerHeight && rect.bottom > 0) {
                showcase.style.backgroundPositionY = (offset * speed) + 'px';
            }
        }
    });
});
