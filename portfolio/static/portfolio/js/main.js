/**
 * Linaysa P. Kasim — Personal Portfolio
 * Vanilla JavaScript: Loader, Sticky Header, Scroll Spy, Mobile Drawer,
 * Scroll-Triggered Reveals, and Progressive AJAX Contact Form Handling.
 */

(function () {
    'use strict';

    const header = document.getElementById('siteHeader');
    const loader = document.getElementById('pageLoader');
    const navToggle = document.getElementById('navToggle');
    const mobileMenu = document.getElementById('mobileMenu');
    const desktopLinks = Array.from(document.querySelectorAll('.nav-link'));
    const mobileLinks = Array.from(document.querySelectorAll('.mobile-nav-link'));
    const allNavLinks = [...desktopLinks, ...mobileLinks];

    /* ---------- 1. Subtle Page Loader ---------- */
    function dismissLoader() {
        document.body.classList.remove('is-loading');
        if (loader) {
            loader.classList.add('is-hidden');
        }
    }

    if (document.readyState === 'complete') {
        setTimeout(dismissLoader, 180);
    } else {
        window.addEventListener('load', function () {
            setTimeout(dismissLoader, 220);
        });
        // Safety fallback so content is never blocked
        setTimeout(dismissLoader, 1200);
    }

    /* ---------- 2. Sticky Header Elevation ---------- */
    function handleHeaderScroll() {
        if (!header) return;
        header.classList.toggle('is-scrolled', window.scrollY > 18);
    }

    window.addEventListener('scroll', handleHeaderScroll, { passive: true });
    handleHeaderScroll();

    /* ---------- 3. Mobile Navigation Drawer ---------- */
    function setMobileMenu(open) {
        if (!navToggle || !mobileMenu) return;
        navToggle.classList.toggle('is-active', open);
        navToggle.setAttribute('aria-expanded', String(open));
        mobileMenu.classList.toggle('is-open', open);
        mobileMenu.setAttribute('aria-hidden', String(!open));
        document.body.classList.toggle('menu-open', open);
    }

    if (navToggle && mobileMenu) {
        navToggle.addEventListener('click', function () {
            const isOpen = mobileMenu.classList.contains('is-open');
            setMobileMenu(!isOpen);
        });

        mobileLinks.forEach(function (link) {
            link.addEventListener('click', function () {
                setMobileMenu(false);
            });
        });

        document.addEventListener('keydown', function (event) {
            if (event.key === 'Escape' && mobileMenu.classList.contains('is-open')) {
                setMobileMenu(false);
                navToggle.focus();
            }
        });

        window.addEventListener('resize', function () {
            if (window.innerWidth > 860 && mobileMenu.classList.contains('is-open')) {
                setMobileMenu(false);
            }
        });
    }

    /* ---------- 4. Smooth Anchor Scrolling with Header Offset ---------- */
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (event) {
            const targetId = anchor.getAttribute('href');
            if (!targetId || targetId === '#') return;
            const target = document.querySelector(targetId);
            if (!target) return;

            event.preventDefault();
            const headerOffset = header ? header.offsetHeight : 78;
            const targetTop = target.getBoundingClientRect().top + window.scrollY - headerOffset + 1;
            window.scrollTo({
                top: Math.max(targetTop, 0),
                behavior: 'smooth',
            });

            if (history.replaceState) {
                history.replaceState(null, '', targetId);
            }
        });
    });

    /* ---------- 5. Active Navigation Indicator (Scroll Spy) ---------- */
    const sectionOrder = [
        { id: 'home', nav: 'home' },
        { id: 'introduction', nav: 'home' },
        { id: 'about', nav: 'about' },
        { id: 'hobbies', nav: 'about' },
        { id: 'work', nav: 'work' },
        { id: 'toolkit', nav: 'toolkit' },
        { id: 'contact', nav: 'contact' },
    ];

    function setActiveNav(navKey) {
        allNavLinks.forEach(function (link) {
            link.classList.toggle('active', link.dataset.section === navKey);
        });
    }

    function updateActiveSection() {
        const scrollPosition = window.scrollY + (header ? header.offsetHeight : 78) + 120;
        let currentNav = 'home';

        for (let i = 0; i < sectionOrder.length; i++) {
            const el = document.getElementById(sectionOrder[i].id);
            if (el && el.offsetTop <= scrollPosition) {
                currentNav = sectionOrder[i].nav;
            }
        }

        // Highlight Contact when near bottom of page
        if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 40) {
            currentNav = 'contact';
        }

        setActiveNav(currentNav);
    }

    window.addEventListener('scroll', updateActiveSection, { passive: true });
    updateActiveSection();

    /* ---------- 6. Scroll-Triggered Reveal Animations ---------- */
    const revealElements = Array.from(document.querySelectorAll('.reveal'));

    if ('IntersectionObserver' in window) {
        const revealObserver = new IntersectionObserver(
            function (entries, observer) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('is-visible');
                        observer.unobserve(entry.target);
                    }
                });
            },
            {
                threshold: 0.12,
                rootMargin: '0px 0px -40px 0px',
            }
        );

        revealElements.forEach(function (el) {
            revealObserver.observe(el);
        });
    } else {
        revealElements.forEach(function (el) {
            el.classList.add('is-visible');
        });
    }

    /* ---------- 7. Contact Form Submission (AJAX + CSRF + Validation) ---------- */
    const contactForm = document.getElementById('contactForm');
    const feedbackRegion = document.getElementById('formFeedback');
    const submitBtn = document.getElementById('submitBtn');

    function clearFormErrors() {
        if (!contactForm) return;
        contactForm.querySelectorAll('.form-group').forEach(function (group) {
            group.classList.remove('has-error');
        });
        contactForm.querySelectorAll('.field-error').forEach(function (errEl) {
            errEl.textContent = '';
        });
    }

    function showFeedback(type, message) {
        if (!feedbackRegion) return;
        feedbackRegion.innerHTML = '';
        const alertEl = document.createElement('div');
        alertEl.className = 'alert alert-' + type;
        alertEl.textContent = message;
        feedbackRegion.appendChild(alertEl);
    }

    if (contactForm) {
        // Clear individual field error as user edits
        contactForm.querySelectorAll('.form-input').forEach(function (input) {
            input.addEventListener('input', function () {
                const group = input.closest('.form-group');
                if (group && group.classList.contains('has-error')) {
                    group.classList.remove('has-error');
                    const errEl = group.querySelector('.field-error');
                    if (errEl) errEl.textContent = '';
                }
            });
        });

        contactForm.addEventListener('submit', async function (event) {
            event.preventDefault();
            clearFormErrors();

            const btnLabel = submitBtn ? submitBtn.querySelector('.btn-label') : null;
            const originalText = btnLabel ? btnLabel.textContent : 'Send Message';

            if (submitBtn) submitBtn.disabled = true;
            if (btnLabel) btnLabel.textContent = 'Sending...';

            try {
                const formData = new FormData(contactForm);
                const csrfInput = contactForm.querySelector('input[name="csrfmiddlewaretoken"]');

                const response = await fetch(contactForm.getAttribute('action') || '/', {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest',
                        'X-CSRFToken': csrfInput ? csrfInput.value : '',
                    },
                });

                const data = await response.json();

                if (response.ok && data.success) {
                    showFeedback('success', data.message);
                    contactForm.reset();
                } else {
                    showFeedback('error', data.message || 'Please check the form fields and try again.');
                    if (data.errors) {
                        Object.entries(data.errors).forEach(function ([field, msgs]) {
                            const group = contactForm.querySelector('.form-group[data-field="' + field + '"]');
                            const errEl = contactForm.querySelector('[data-error-for="' + field + '"]');
                            if (group) group.classList.add('has-error');
                            if (errEl && Array.isArray(msgs) && msgs.length) {
                                errEl.textContent = msgs[0];
                            }
                        });
                    }
                }
            } catch (error) {
                showFeedback('error', 'Something went wrong while sending your message. Please try again.');
            } finally {
                if (submitBtn) submitBtn.disabled = false;
                if (btnLabel) btnLabel.textContent = originalText;
            }
        });
    }
})();
