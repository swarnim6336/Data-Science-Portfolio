// Initialize Lenis Smooth Scroll
const lenis = new Lenis({
    duration: 1.2,
    easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
    smoothWheel: true
});

function raf(time) {
    lenis.raf(time);
    requestAnimationFrame(raf);
}

requestAnimationFrame(raf);

// GSAP Animations
gsap.registerPlugin(ScrollTrigger);

// Hero Reveal
const heroTl = gsap.timeline();

heroTl.to(".reveal-text", {
    y: 0,
    opacity: 1,
    duration: 1.5,
    stagger: 0.2,
    ease: "power4.out"
});

// Scroll Reveal Sections
const revealUps = document.querySelectorAll(".reveal-up");

revealUps.forEach(reveal => {
    gsap.to(reveal, {
        y: 0,
        opacity: 1,
        duration: 1.2,
        ease: "power3.out",
        scrollTrigger: {
            trigger: reveal,
            start: "top 85%",
            end: "bottom 20%",
            toggleActions: "play none none reverse"
        }
    });
});

// Navbar background change on scroll
ScrollTrigger.create({
    start: 'top -80',
    onUpdate: (self) => {
        if (self.direction === 1) {
            gsap.to(".navbar", { background: "rgba(12, 12, 12, 0.95)", backdropFilter: "blur(10px)", padding: "15px 40px", duration: 0.3 });
        } else {
            gsap.to(".navbar", { background: "transparent", backdropFilter: "blur(0px)", padding: "30px 40px", duration: 0.3 });
        }
    }
});

// Parallax effect on Hero Blob
gsap.to(".hero-blob", {
    yPercent: 50,
    ease: "none",
    scrollTrigger: {
        trigger: ".hero-section",
        start: "top top",
        end: "bottom top",
        scrub: true
    }
});

// Project cards scale animation
const projectCards = document.querySelectorAll(".project-card");

projectCards.forEach(card => {
    gsap.from(card.querySelector(".project-img"), {
        scale: 1.2,
        duration: 1.5,
        ease: "power2.out",
        scrollTrigger: {
            trigger: card,
            start: "top 90%",
            toggleActions: "play none none none"
        }
    });
});
