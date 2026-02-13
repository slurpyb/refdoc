# Foundations

Build on what exists. New technologies succeed when they leverage established ones, not when they start from scratch.

## Principles

### Stand on the shoulders of giants

Every successful web technology builds on preceding layers. The web builds on the internet, which builds on telephone infrastructure, which builds on telegraph cables. HTTP builds on TCP/IP. HTML builds on SGML. Do not reinvent what already works.

### Decentralized architecture is robust architecture

The internet has no centre. This gives the network its robustness. It was designed to route around damage. A dumb network that doesn't care about packet contents allows any application to run on top of it: email, FTP, the web.

> The open architecture of the internet reflected the liberal worldview of its creators.

### Simplicity beats sophistication

The web's linking model was rejected by the hypertext community as "hopelessly naive" because it lacked two-way linking. But one-way linking was so simple that anyone could do it. That simplicity drove adoption. The web succeeded where more sophisticated hypertext systems failed.

> The simplicity of the web turned out to be the secret of its success.

### Liberal error handling enables growth

When a browser encounters an HTML element it doesn't recognise, it ignores the tags and displays the content. Tim Berners-Lee's instruction for the unknown `NEXTID` element: "Browser software may ignore this tag." This decision enabled HTML to grow from 21 elements to 121 without breaking older browsers.

### Build for interoperability from day one

As soon as there were two web browsers (WorldWideWeb and Line Mode Browser), interoperability and backwards compatibility became essential. The Line Mode Browser was simple but ran on any machine, making the web accessible to everyone. Reach beats richness.

## For code

- Layer new features on existing foundations rather than replacing what works
- Design protocols and APIs that ignore what they don't understand rather than failing
- Prefer simple, widely-supported solutions over sophisticated ones with narrow support
- Make the default behaviour useful even when advanced features are absent
- Test across the widest possible range of environments, not just the latest
