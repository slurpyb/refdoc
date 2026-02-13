# Languages

Declarative languages (HTML, CSS) are resilient by design. Imperative languages (JavaScript) are fragile. Use the least powerful language that can do the job.

## Principles

### Postel's Law (the Robustness Principle)

> Be conservative in what you send; be liberal in what you accept.

HTML and CSS follow this law. Browsers skip what they can't parse and continue. JavaScript does not. A single error halts the entire script.

### Declarative vs imperative

**Declarative** (HTML, CSS): Describe desired outcomes. The browser decides how to achieve them. Easier to learn. Errors are recoverable. Loosely coupled to implementation.

**Imperative** (JavaScript): Provide step-by-step instructions. More power and precision. But one misplaced character can break everything. No graceful degradation.

### Popular patterns migrate from imperative to declarative

Hover effects started in JavaScript, moved to CSS `:hover`. Form validation started in JavaScript, moved to HTML `required` and `type` attributes. When a feature becomes declarative, it becomes more robust and easier to author. Prefer the declarative version when it exists.

### JavaScript is fragile in ways HTML and CSS are not

HTML renders incrementally as it downloads. JavaScript must be downloaded in its entirety before it can execute. Every user is a non-JavaScript user until the JavaScript finishes loading -- if it finishes loading.

Points of failure (Stuart Langridge): HTTP request fails, corporate firewall blocks it, ISP interferes, user disabled JS, browser extensions alter the DOM, CDN is down, browser doesn't support the JS you wrote.

> This doesn't mean that web designers shouldn't use JavaScript. But it does mean that web designers shouldn't *rely* on JavaScript when a simpler solution exists.

### The web is a continuum, not a platform

A platform (iOS, Android, Flash) gives you 100% or 0%. You either have the runtime or you don't. The web gives you a percentage: some users get 80% of your features, some get 50%, some get 20%. The web is not binary. It is a spectrum.

> The web isn't a platform. It's a continuum.

Thinking of the web as a platform is a category error. Platforms are controlled and predictable. The web is chaotic and unpredictable.

### XHTML 2.0 failed because of draconian error handling

XHTML 2.0 proposed that a single error should halt all rendering. Web designers rightly rejected it. Yet many later built entire sites in JavaScript, which has the same unforgiving error model.

## For code

- Use HTML and CSS for anything they can handle before reaching for JavaScript
- If JavaScript fails, the core content and functionality should still be available
- Never require JavaScript to render text content that could be in the initial HTML
- HTML can be rendered incrementally; JavaScript cannot. Put content in HTML.
- Test with JavaScript disabled to verify core functionality survives
- Treat JavaScript as an enhancement layer, not a foundation layer
