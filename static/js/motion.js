/**
 * 🌊 GreenHouse Ultra Premium Motion & Interactions
 * ✨ Ocean Sunset Theme with Advanced Effects
 * 🎨 Interactive Particles, Morphing Shapes, Mouse Trails
 * 💫 Next-Level User Experience
 */

(function () {
  "use strict";

  // Check for reduced motion preference
  const prefersReducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (prefersReducedMotion) {
    document.documentElement.classList.remove("motion-ready");
    return;
  }

  // ========== CREATE FLOATING ORBS ========== //
  function createFloatingOrbs() {
    const orbsContainer = document.createElement('div');
    orbsContainer.style.cssText = `
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: -1;
      overflow: hidden;
    `;

    // Create 3 large orbs
    const orbColors = [
      'radial-gradient(circle, rgba(255, 107, 53, 0.4), transparent)',
      'radial-gradient(circle, rgba(176, 106, 179, 0.4), transparent)',
      'radial-gradient(circle, rgba(69, 104, 220, 0.4), transparent)'
    ];

    const orbPositions = [
      { top: '10%', left: '10%', size: 400, delay: 0 },
      { top: '50%', right: '10%', size: 500, delay: 5 },
      { bottom: '10%', left: '50%', size: 350, delay: 10 }
    ];

    orbPositions.forEach((pos, i) => {
      const orb = document.createElement('div');
      orb.className = `orb orb-${i + 1}`;
      orb.style.cssText = `
        position: fixed;
        width: ${pos.size}px;
        height: ${pos.size}px;
        background: ${orbColors[i]};
        border-radius: 50%;
        filter: blur(80px);
        opacity: 0.4;
        animation: float 20s ease-in-out infinite;
        animation-delay: ${pos.delay}s;
        ${pos.top ? `top: ${pos.top};` : ''}
        ${pos.bottom ? `bottom: ${pos.bottom};` : ''}
        ${pos.left ? `left: ${pos.left};` : ''}
        ${pos.right ? `right: ${pos.right};` : ''}
      `;
      orbsContainer.appendChild(orb);
    });

    document.body.appendChild(orbsContainer);
  }

  // ========== ADVANCED PARTICLE SYSTEM ========== //
  function createAdvancedParticles() {
    const canvas = document.createElement('canvas');
    canvas.style.cssText = `
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: -1;
    `;
    document.body.appendChild(canvas);

    const ctx = canvas.getContext('2d');
    let particles = [];
    let mouse = { x: 0, y: 0 };

    function resize() {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    }

    resize();
    window.addEventListener('resize', resize);

    class Particle {
      constructor() {
        this.x = Math.random() * canvas.width;
        this.y = Math.random() * canvas.height;
        this.size = Math.random() * 3 + 1;
        this.speedX = Math.random() * 1 - 0.5;
        this.speedY = Math.random() * 1 - 0.5;
        this.color = this.getRandomColor();
        this.opacity = Math.random() * 0.5 + 0.3;
      }

      getRandomColor() {
        const colors = [
          'rgba(255, 107, 53',
          'rgba(255, 94, 120',
          'rgba(176, 106, 179',
          'rgba(69, 104, 220'
        ];
        return colors[Math.floor(Math.random() * colors.length)];
      }

      update() {
        this.x += this.speedX;
        this.y += this.speedY;

        // Mouse interaction
        const dx = mouse.x - this.x;
        const dy = mouse.y - this.y;
        const distance = Math.sqrt(dx * dx + dy * dy);

        if (distance < 100) {
          const force = (100 - distance) / 100;
          this.x -= (dx / distance) * force * 2;
          this.y -= (dy / distance) * force * 2;
        }

        // Wrap around screen
        if (this.x < 0) this.x = canvas.width;
        if (this.x > canvas.width) this.x = 0;
        if (this.y < 0) this.y = canvas.height;
        if (this.y > canvas.height) this.y = 0;
      }

      draw() {
        ctx.fillStyle = `${this.color}, ${this.opacity})`;
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
        ctx.fill();

        // Draw connections
        particles.forEach(particle => {
          const dx = this.x - particle.x;
          const dy = this.y - particle.y;
          const distance = Math.sqrt(dx * dx + dy * dy);

          if (distance < 120) {
            ctx.strokeStyle = `${this.color}, ${0.1 * (1 - distance / 120)})`;
            ctx.lineWidth = 0.5;
            ctx.beginPath();
            ctx.moveTo(this.x, this.y);
            ctx.lineTo(particle.x, particle.y);
            ctx.stroke();
          }
        });
      }
    }

    // Create particles
    for (let i = 0; i < 50; i++) {
      particles.push(new Particle());
    }

    // Mouse tracking
    document.addEventListener('mousemove', (e) => {
      mouse.x = e.clientX;
      mouse.y = e.clientY;
    });

    // Animation loop
    function animate() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      particles.forEach(particle => {
        particle.update();
        particle.draw();
      });

      requestAnimationFrame(animate);
    }

    animate();
  }

  // ========== SMOOTH SCROLL ========== //
  function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
      anchor.addEventListener('click', function (e) {
        const href = this.getAttribute('href');
        if (href === '#' || href === '#content') {
          e.preventDefault();
          const target = document.querySelector(href === '#' ? 'body' : href);
          if (target) {
            target.scrollIntoView({
              behavior: 'smooth',
              block: 'start'
            });
          }
        }
      });
    });
  }

  // ========== SCROLL REVEAL ========== //
  function initScrollReveal() {
    if (!("IntersectionObserver" in window)) {
      return;
    }

    const candidates = document.querySelectorAll(
      ".page-head, .hero, .section, .grid, .list, .card, .messages .message"
    );

    candidates.forEach(el => {
      if (!el.hasAttribute("data-reveal")) {
        el.setAttribute("data-reveal", "");
      }
    });

    const observer = new IntersectionObserver(
      entries => {
        entries.forEach(entry => {
          if (!entry.isIntersecting) return;

          const target = entry.target;
          target.classList.add("is-revealed");

          // Stagger children
          if (
            target.classList.contains("section") ||
            target.classList.contains("grid") ||
            target.classList.contains("list")
          ) {
            window.requestAnimationFrame(() => {
              const items = target.querySelectorAll(":scope > *, .grid > *, .list > *, .card");
              const limit = Math.min(items.length, 15);

              for (let i = 0; i < limit; i++) {
                const el = items[i];
                if (el.hasAttribute("data-reveal-child")) continue;
                el.setAttribute("data-reveal-child", "");
                el.style.setProperty("--reveal-delay", `${i * 100}ms`);
              }
            });
          }

          observer.unobserve(target);
        });
      },
      { root: null, rootMargin: "0px 0px -10% 0px", threshold: 0.1 }
    );

    document.querySelectorAll("[data-reveal]").forEach(el => {
      observer.observe(el);
    });
  }

  // ========== NAVBAR SCROLL EFFECT ========== //
  function initNavbarEffect() {
    const navbar = document.querySelector('.topbar');
    if (!navbar) return;

    let lastScroll = 0;

    window.addEventListener('scroll', () => {
      const currentScroll = window.pageYOffset;

      if (currentScroll > 100) {
        navbar.classList.add('scrolled');
        navbar.style.boxShadow = '0 10px 40px rgba(0, 0, 0, 0.15)';
        navbar.style.background = 'rgba(255, 255, 255, 0.15)';
      } else {
        navbar.classList.remove('scrolled');
        navbar.style.boxShadow = '0 4px 30px rgba(0, 0, 0, 0.1)';
        navbar.style.background = 'rgba(255, 255, 255, 0.1)';
      }

      lastScroll = currentScroll;
    });
  }

  // ========== 3D CARD TILT EFFECT ========== //
  function initCardTilt() {
    const cards = document.querySelectorAll('.card');

    cards.forEach(card => {
      card.addEventListener('mousemove', (e) => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;

        const centerX = rect.width / 2;
        const centerY = rect.height / 2;

        const rotateX = (y - centerY) / 15;
        const rotateY = (centerX - x) / 15;

        card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-10px) scale(1.02)`;
      });

      card.addEventListener('mouseleave', () => {
        card.style.transform = '';
      });
    });
  }

  // ========== BUTTON RIPPLE EFFECT ========== //
  function initButtonRipple() {
    const buttons = document.querySelectorAll('.btn');

    buttons.forEach(button => {
      button.addEventListener('click', function (e) {
        const ripple = document.createElement('span');
        const rect = this.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        const x = e.clientX - rect.left - size / 2;
        const y = e.clientY - rect.top - size / 2;

        ripple.style.cssText = `
          position: absolute;
          width: ${size}px;
          height: ${size}px;
          left: ${x}px;
          top: ${y}px;
          background: radial-gradient(circle, rgba(255, 255, 255, 0.8), transparent);
          border-radius: 50%;
          transform: scale(0);
          animation: ripple 0.7s ease-out;
          pointer-events: none;
          z-index: 10;
        `;

        this.appendChild(ripple);

        setTimeout(() => ripple.remove(), 700);
      });
    });

    // Add ripple animation
    if (!document.getElementById('ripple-style')) {
      const style = document.createElement('style');
      style.id = 'ripple-style';
      style.textContent = `
        @keyframes ripple {
          to {
            transform: scale(4);
            opacity: 0;
          }
        }
      `;
      document.head.appendChild(style);
    }
  }

  // ========== FORM ENHANCEMENTS ========== //
  function initFormEnhancements() {
    // Prevent double submit
    document.addEventListener('submit', function (evt) {
      const form = evt.target;
      if (!form || form.tagName !== 'FORM') return;
      if (form.hasAttribute('data-no-submit-motion')) return;

      if (typeof form.checkValidity === 'function' && !form.checkValidity()) {
        return;
      }

      form.setAttribute('aria-busy', 'true');

      const submits = form.querySelectorAll('button[type="submit"], input[type="submit"]');
      submits.forEach(btn => {
        try {
          btn.classList.add('is-submitting');
          btn.disabled = true;

          // Add loading spinner
          const originalText = btn.textContent;
          btn.innerHTML = '<span class="loading"></span> ' + originalText;
        } catch (e) {
          // ignore
        }
      });
    }, true);

    // Floating labels effect
    const inputs = document.querySelectorAll('input, textarea, select');
    inputs.forEach(input => {
      input.addEventListener('focus', function () {
        this.parentElement?.classList.add('focused');
        this.style.transform = 'scale(1.01)';
      });

      input.addEventListener('blur', function () {
        if (!this.value) {
          this.parentElement?.classList.remove('focused');
        }
        this.style.transform = '';
      });
    });
  }

  // ========== MAGNETIC CURSOR EFFECT ========== //
  function initMagneticCursor() {
    const magneticElements = document.querySelectorAll('.btn, .nav-link, .brand');

    magneticElements.forEach(el => {
      el.addEventListener('mousemove', function (e) {
        const rect = this.getBoundingClientRect();
        const x = e.clientX - rect.left - rect.width / 2;
        const y = e.clientY - rect.top - rect.height / 2;

        const moveX = x * 0.15;
        const moveY = y * 0.15;

        this.style.transform = `translate(${moveX}px, ${moveY}px)`;
      });

      el.addEventListener('mouseleave', function () {
        this.style.transform = '';
      });
    });
  }

  // ========== PARALLAX SCROLL EFFECT ========== //
  function initParallaxScroll() {
    const parallaxElements = document.querySelectorAll('.hero-card, .page-head');

    window.addEventListener('scroll', () => {
      const scrolled = window.pageYOffset;

      parallaxElements.forEach((el, index) => {
        const speed = 0.3 + (index * 0.1);
        const yPos = -(scrolled * speed);
        el.style.transform = `translateY(${yPos}px)`;
      });
    });
  }

  // ========== GRADIENT ANIMATION ON SCROLL ========== //
  function initGradientAnimation() {
    const gradientElements = document.querySelectorAll('h1, .hero-title, .section-title, .brand-text');

    window.addEventListener('scroll', () => {
      const scrollPercent = (window.pageYOffset / (document.documentElement.scrollHeight - window.innerHeight)) * 100;

      gradientElements.forEach(el => {
        el.style.backgroundPosition = `${scrollPercent}% 50%`;
      });
    });
  }

  // ========== INTERSECTION ANIMATIONS ========== //
  function initIntersectionAnimations() {
    const animatedElements = document.querySelectorAll('.card, .btn, .badge');

    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.style.animation = 'fadeInUp 0.6s ease-out forwards';
        }
      });
    }, { threshold: 0.1 });

    animatedElements.forEach(el => observer.observe(el));
  }

  // ========== MOUSE TRAIL EFFECT ========== //
  function initMouseTrail() {
    const trail = [];
    const trailLength = 15;
    const colors = [
      'rgba(255, 107, 53, 0.6)',
      'rgba(255, 94, 120, 0.6)',
      'rgba(176, 106, 179, 0.6)',
      'rgba(69, 104, 220, 0.6)'
    ];

    for (let i = 0; i < trailLength; i++) {
      const dot = document.createElement('div');
      const colorIndex = Math.floor(i / (trailLength / colors.length));
      const opacity = 0.8 - (i * 0.05);

      dot.style.cssText = `
        position: fixed;
        width: ${12 - i * 0.5}px;
        height: ${12 - i * 0.5}px;
        background: radial-gradient(circle, ${colors[colorIndex]}, transparent);
        border-radius: 50%;
        pointer-events: none;
        z-index: 9999;
        transition: transform 0.15s ease-out;
        opacity: ${opacity};
      `;
      document.body.appendChild(dot);
      trail.push(dot);
    }

    let mouseX = 0;
    let mouseY = 0;
    let positions = Array(trailLength).fill({ x: 0, y: 0 });

    document.addEventListener('mousemove', (e) => {
      mouseX = e.clientX;
      mouseY = e.clientY;
    });

    function animateTrail() {
      positions.unshift({ x: mouseX, y: mouseY });
      positions.pop();

      trail.forEach((dot, index) => {
        const pos = positions[index];
        dot.style.left = pos.x - (12 - index * 0.5) / 2 + 'px';
        dot.style.top = pos.y - (12 - index * 0.5) / 2 + 'px';
      });

      requestAnimationFrame(animateTrail);
    }

    animateTrail();
  }

  // ========== HOVER GLOW EFFECT ========== //
  function initHoverGlow() {
    const glowElements = document.querySelectorAll('.btn-primary, .badge, .brand-mark');

    glowElements.forEach(el => {
      el.addEventListener('mouseenter', function () {
        this.style.filter = 'brightness(1.15) drop-shadow(0 0 20px rgba(255, 107, 53, 0.6))';
      });

      el.addEventListener('mouseleave', function () {
        this.style.filter = '';
      });
    });
  }

  // ========== TEXT REVEAL ANIMATION ========== //
  function initTextReveal() {
    const textElements = document.querySelectorAll('.hero-title, .section-title');

    textElements.forEach(el => {
      const text = el.textContent;
      el.textContent = '';

      text.split('').forEach((char, index) => {
        const span = document.createElement('span');
        span.textContent = char;
        span.style.cssText = `
          display: inline-block;
          opacity: 0;
          transform: translateY(20px);
          animation: charFadeIn 0.5s ease-out forwards;
          animation-delay: ${index * 0.03}s;
        `;
        el.appendChild(span);
      });
    });

    const style = document.createElement('style');
    style.textContent = `
      @keyframes charFadeIn {
        to {
          opacity: 1;
          transform: translateY(0);
        }
      }
    `;
    document.head.appendChild(style);
  }

  // ========== INITIALIZE ALL ========== //
  function init() {
    try {
      console.log('🌊 Initializing Ocean Sunset Ultra Premium UI...');

      createFloatingOrbs();
      createAdvancedParticles();
      initSmoothScroll();
      initScrollReveal();
      initNavbarEffect();
      initCardTilt();
      initButtonRipple();
      initFormEnhancements();
      initMagneticCursor();
      initGradientAnimation();
      initIntersectionAnimations();
      initHoverGlow();

      // Optional effects (can be performance-intensive)
      // Uncomment to enable:
      // initParallaxScroll();
      // initMouseTrail();
      // initTextReveal();

      console.log('✨ Ocean Sunset UI initialized successfully!');
    } catch (e) {
      console.error('Motion initialization error:', e);
    }
  }

  // Initialize when DOM is ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();
