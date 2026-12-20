A CDN (content delivery network) is a large set of servers in many cities that store copies of a website's files. When you visit the site, a CDN server near you sends you the files. The main reason the site loads faster is that the data travels a much shorter distance.

## How a CDN works

The website's own server is called the **origin**. The CDN's servers are called **edge servers**, and a CDN company runs hundreds of them around the world.

1. You type the website's address. The site's DNS settings point to the CDN, so the CDN directs you to a nearby edge server. It does this by DNS answers or by a routing method called anycast.
2. Your browser asks the edge server for a file, such as an image or a JavaScript file.
3. If the edge server has a copy of that file, it sends the copy to you. This is a **cache hit**.
4. If the edge server has no copy, it gets the file from the origin, sends it to you, and keeps a copy. This is a **cache miss**. The next visitor in your area then gets a cache hit.

## Why this makes the page faster

### Shorter distance

Data in a fiber-optic cable travels at about 200,000 km per second. Sydney and New York are about 16,000 km apart. So one round trip between them takes at least 160 ms, and in practice it takes about 200 ms or more.

Before a browser receives the first byte of a page, it needs several round trips. It must look up the address, open a TCP connection, set up encryption with TLS, and send the request. Say this takes 4 round trips:

| Server location | Round trip | Time before the first byte |
|---|---|---|
| Origin in New York, user in Sydney | 200 ms | about 800 ms |
| Edge server in Sydney | 10 ms | about 40 ms |

A page also loads dozens of files, so the saving adds up across the page.

### Less load on the origin

The edge servers answer most requests, so the origin receives far fewer of them. The origin then has more capacity for the requests that it must handle itself, such as logins and checkouts. The edge servers can also handle sudden spikes in traffic, so the site keeps working when many people visit at once.

### Other optimizations

Most CDNs also compress files, convert images to smaller formats, and support newer protocols such as HTTP/2 and HTTP/3. They keep open connections to the origin, so a cache miss does not need a new connection setup each time.

## How the site controls caching

The origin tells the CDN how long to keep each file with HTTP headers. For example:

```
Cache-Control: public, max-age=31536000
```

This header tells the CDN and the browser that they can keep the file for one year (31,536,000 seconds).

## Caveats

- After you change a file, edge servers may keep sending the old copy until it expires. The common fix is to put a version in the file name, such as `app.3f9a1c.js`. Then a new version has a new name, and caches fetch it as a new file. You can also tell the CDN to delete (purge) a cached file.
- A CDN helps most with static files: images, video, CSS, JavaScript, and fonts. Pages that differ for each user, such as an account page or a shopping cart, usually cannot be cached. For those, the request still goes to the origin.
- A CDN does not make a slow origin faster. If your database query takes 2 seconds, a cache miss still takes 2 seconds or more.
- If you cache a page that contains private data by mistake, the CDN can send one user's data to another user. Check the cache headers on any page that depends on a login.
