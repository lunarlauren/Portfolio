import {admin,track} from './analytics.js';
// Route portfolio pages and preserve links shared before the /ux move.
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const path = url.pathname;
    if(path==='/studio-dashboard.html') return new Response('Not found',{status:404});
    if(path==='/admin'||path.startsWith('/admin/')) return admin(request,env);
    if (path.startsWith('/case-studies/')) {
      url.pathname = '/ux' + path;
      return Response.redirect(url.href, 301);
    }
    if (/^\/UX(?:\/|$)/.test(path)) {
      url.pathname = path.replace(/^\/UX/, '/ux');
      return Response.redirect(url.href, 301);
    }
    if (path === '/art' || path.startsWith('/art/')) {
      url.pathname = '/characterart/' + path.slice('/art'.length).replace(/^\//, '');
      return Response.redirect(url.href, 301);
    }
    // /hoylu2 is another address for the second Hoylu concept (V2), which lives at /hoyluv2/.
    if (path === '/hoylu2' || path.startsWith('/hoylu2/')) {
      url.pathname = '/hoyluv2/' + path.slice('/hoylu2'.length).replace(/^\//, '');
      return Response.redirect(url.href, 301);
    }
    if (path === '/ux' || path === '/characterart' || /^\/hoylu(v\d+)?$/.test(path)) {
      url.pathname += '/';
      return Response.redirect(url.href, 301);
    }
    if (path.startsWith('/ux/case-studies/')) {
      url.pathname = '/ux/';
      return env.ASSETS.fetch(new Request(url, request));
    }
    let response=await env.ASSETS.fetch(request);
    const hoyluConcept = /^\/hoylu(v\d+)?\//.test(path);   // every version of the Hoylu concept: /hoylu/, /hoyluv2/, /hoyluv3/ …
    if (hoyluConcept) {
      // Concept work: keep every /hoylu file out of search results.
      response=new Response(response.body,response);
      response.headers.set('X-Robots-Tag','noindex, nofollow, noarchive');
      // Repeat visits: files whose address changes when they change (the ?v= on
      // styles.css and script.js, and the font) are kept for a year without
      // re-checking; images for a day; the page itself is always re-checked.
      if(response.ok){
        if(url.searchParams.has('v')||/^\/hoylu(v\d+)?\/fonts\//.test(path)) response.headers.set('Cache-Control','public, max-age=31536000, immutable');
        else if(/\.(svg|webp|jpg|png)$/.test(path)) response.headers.set('Cache-Control','public, max-age=86400, stale-while-revalidate=604800');
      }
    }
    if(response.ok && ctx) ctx.waitUntil(track(request,env).catch(console.error));
    return response;
  }
};
