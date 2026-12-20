A CDN (content delivery network) is a large set of servers that a company places in many cities around the world. Each server keeps copies of a website's files, such as images, scripts, and videos. When you open the site, your browser gets those files from the CDN server closest to you. The files then travel a much shorter distance, so the page loads faster.

## Why distance matters

A website's files live on a computer called the origin server. Suppose the origin server is in Virginia, USA, and you are in Sydney, Australia. The two cities are about 16,000 km apart. Data in a fiber-optic cable moves at about 200,000 km per second, so one trip from Sydney to Virginia takes at least 80 milliseconds (ms). A round trip, where your request goes out and the answer comes back, takes at least 160 ms. In practice it often takes 200 ms or more, because cables do not follow a straight line and each network device on the path adds some delay.

One page load needs many round trips. Your browser first needs about two or three round trips to set up a secure connection to the server. Then it requests the HTML page, which is the main document that lists the other files the page needs. After that, it requests those other files. If the page needs five sequential round trips, a user in Sydney waits about 1 second before the page is ready, just for the data to travel.

If a CDN server is in Sydney, each round trip might take 10 ms. The same five round trips then take about 50 ms instead of 1 second.

## How the CDN gets the files

The CDN uses caching. A cache is a stored copy of data that a computer keeps so that it doesn't have to fetch the data again. The process works like this:

1. The first user in Sydney requests an image. The Sydney CDN server does not have it yet, so it fetches the image from the origin server in Virginia. This first request is slow. It is called a cache miss.
2. The Sydney server saves a copy of the image and sends it to the user.
3. The next user in Sydney requests the same image. The Sydney server sends its saved copy right away. This is called a cache hit, and it is fast.

The website owner controls how long the CDN keeps each copy. They set this with HTTP headers, which are short instructions that the server sends along with each file. For example, the header `Cache-Control: max-age=86400` tells the CDN to keep the file for 86,400 seconds, which is one day.

## Other ways a CDN helps

- The origin server receives far fewer requests, because the CDN answers most of them. So the origin server stays fast when traffic rises.
- Many CDNs compress files before they send them, so less data travels over the network.
- The CDN sets up the secure connection with your browser from the nearby server. As a result, the slow setup round trips also happen over a short distance.

## Limits and things to watch

- A CDN helps most with static files, which are files that are the same for every user, such as logos, CSS stylesheets, and JavaScript files. A personal page, such as your bank balance or your shopping cart, is different for each user. The CDN usually must forward those requests to the origin server, so they get less speed benefit.
- If you change a file on the origin server, the CDN can keep serving the old copy until its storage time runs out. To fix this, you can tell the CDN to delete its copy (this is called a purge). Many sites also put a version number in the file name, such as `app.v42.js`, so that a new version gets a new name.
- A CDN cannot fix a page that is slow for other reasons, such as very large images or slow code on the server.
