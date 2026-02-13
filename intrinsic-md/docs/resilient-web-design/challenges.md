# Challenges

Embrace uncertainty. The web's future is unknowable. Build backwards-compatible, future-friendly systems. Prioritise user needs over developer convenience.

## Principles

### "This is too simple" is always the first reaction

CSS layouts were dismissed as too simple for large projects -- until Wired.com and ESPN.com shipped with CSS. Responsive design was dismissed as too simple for large projects -- until the Boston Globe shipped responsive. Progressive enhancement faces the same objection. The pattern repeats. Simplicity scales.

### It gets easier with practice

The first CSS layout was hard. The second was easier. The first responsive site was hard. The second was easier. The first progressively enhanced site will be hard. The second won't be. After a while, it becomes normal.

### Not everything needs to work for everyone

Progressive enhancement does not mean every feature is available to every browser. It means *core functionality* is available to everyone. Prioritise ruthlessly.

> If you build pages with the idea that parts other than HTML are optional, you'll create a better and stronger web page.
> -- UK Government Service Design Manual

The UK Government's simplified version:
1. First, just make it work.
2. Second, make it work better.

### User needs trump developer convenience

Tools, frameworks, and libraries are built to prioritise developer needs. That's valuable but secondary. When forced to choose between making something the user's problem or the developer's problem, make it the developer's problem.

> When I'm confronted with a problem, and I have the choice of making it the user's problem or my problem, I'll make it my problem every time.

### Choose tools that match your philosophy

Every framework has a philosophy because every framework was written by people. If the framework's philosophy clashes with resilient web design, you will fight it constantly. Ask: "Does its approach match my own philosophy?" before adopting.

### Be future-friendly, not future-proof

You cannot predict future devices, browsers, or contexts. The only certainty is uncertainty.

> Disruption will only accelerate. The quantity and diversity of connected devices -- many of which we haven't imagined yet -- will explode.

The future-friendly principles:
1. Acknowledge and embrace unpredictability.
2. Think and behave in a future-friendly way.
3. Help others do the same.

**The best way to be future-friendly is to be backwards-compatible.**

### Reject false assumptions

Historical assumptions that were wrong: everyone has a 640px/800px/1024px monitor. Everyone has Flash. Everyone has broadband. Everyone has a mouse. New assumptions that are also wrong: everyone on a phone is in a hurry. Every phone has a touchscreen. Every phone browser supports JavaScript.

> It is far better to grasp the universe as it really is than to persist in delusion, however satisfying and reassuring.
> -- Carl Sagan

### You don't need permission

Progressive enhancement is a hidden mark of quality. Most people won't notice it. You can adopt it without convincing your boss or your clients, because if they don't care about the approach, they also won't notice you're using it.

> It's easier to ask forgiveness than it is to get permission.
> -- Grace Hopper

## For code

- Start every feature with the question: "What if this enhancement fails?"
- Build core functionality in HTML that works without CSS or JavaScript
- Do not assume screen size, input method, connection speed, or JS availability
- When choosing a framework, verify its philosophy aligns with progressive enhancement
- Make resilience invisible to stakeholders -- ship it without asking permission
- Accept that some duplication (client and server logic) is the cost of resilience
- The time invested in a solid foundation pays back with freedom to experiment on top
