A **CDN (Content Delivery Network)** is a network of servers spread across many locations around the world that store copies of a website's content and deliver it to users from whichever server is closest to them.

## The problem it solves

Suppose a website's server (the **origin**) is in Virginia. A visitor in Sydney has to send every request across the planet and wait for the response to come back. Even at the speed of light through fiber, that round trip takes a noticeable fraction of a second, and loading a page involves many requests (HTML, CSS, JavaScript, images, fonts). Those delays add up.

## How a CDN works

1. The CDN runs servers in many data centers worldwide, called **edge servers** or **points of presence (PoPs)**.
2. When a user requests the site, DNS or network routing (often **anycast**) directs them to the nearest edge server.
3. If that edge server already has the requested file **cached**, it sends it immediately (a **cache hit**).
4. If not (a **cache miss**), the edge server fetches it from the origin once, sends it to the user, and keeps a copy for the next visitors in that region.

## Why it makes sites load faster

- **Shorter distance = lower latency.** Content travels from a server maybe tens of miles away instead of thousands. This is the biggest win.
- **Less load on the origin.** Most requests are answered by the CDN, so the origin server isn't overwhelmed and can respond faster to the requests it does get.
- **Faster connection setup.** Establishing a secure HTTPS connection takes several round trips. Doing that with a nearby edge server is much quicker. CDNs also keep warm, optimized connections back to the origin.
- **Optimization features.** Many CDNs automatically compress files (gzip/Brotli), resize or convert images to efficient formats (like WebP/AVIF), and support modern protocols like HTTP/2 and HTTP/3.
- **Better handling of traffic spikes.** Load is spread across many servers, so a sudden surge doesn't slow everything down.

## What gets cached

CDNs are best at **static content**: images, videos, CSS, JavaScript, and fonts. Dynamic or personalized content (like a logged-in user's dashboard) is harder to cache, though modern CDNs can still speed it up through optimized routing and by running code at the edge.

## Other benefits

- **Reliability:** If one edge server goes down, traffic is routed to another.
- **Security:** CDNs absorb DDoS attacks and often include web application firewalls.
- **Lower bandwidth costs** for the site owner, since the origin serves less data.

Well-known CDN providers include Cloudflare, Akamai, Fastly, and Amazon CloudFront.
