import {admin,track} from './analytics.js';
import {hoyluGate} from './hoylu-gate.js';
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
    if (path === '/ux' || path === '/characterart' || path === '/hoylu') {
      url.pathname += '/';
      return Response.redirect(url.href, 301);
    }
    if (path.startsWith('/ux/case-studies/')) {
      url.pathname = '/ux/';
      return env.ASSETS.fetch(new Request(url, request));
    }
    if (path.startsWith('/hoylu/')) {
      // Private: a password is needed to see anything under /hoylu.
      const gate=await hoyluGate(request,env);
      if(gate) return gate;
    }
    let response=await env.ASSETS.fetch(request);
    if (path.startsWith('/hoylu/')) {
      // Concept work: keep every /hoylu file out of search results.
      response=new Response(response.body,response);
      response.headers.set('X-Robots-Tag','noindex, nofollow, noarchive');
      // Repeat visits: files whose address changes when they change (the ?v= on
      // styles.css and script.js, and the font) are kept for a year without
      // re-checking; images for a day; the page itself is always re-checked.
      // 'private': behind the password, so only the visitor's browser keeps them.
      if(response.ok){
        if(url.searchParams.has('v')||path.startsWith('/hoylu/fonts/')) response.headers.set('Cache-Control','private, max-age=31536000, immutable');
        else if(/\.(svg|webp|jpg|png)$/.test(path)) response.headers.set('Cache-Control','private, max-age=86400, stale-while-revalidate=604800');
      }
    }
    if(response.ok && ctx) ctx.waitUntil(track(request,env).catch(console.error));
    return response;
  }
};
