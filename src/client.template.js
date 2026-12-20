/**
 * Soft Focus — DeepSeek Harness theme client entry.
 * Generated from src/client.template.js by scripts/build.py. Do not edit root
 * client.js or lib/index.js by hand; edit src/theme.css and src/tokens.json.
 */
window.__ModuleLoader__.load({
  id: 'dsh-theme-soft-focus',
  factory(require) {
    const React = require('react');
    const h = React.createElement;

    // Filled at build time. CSS is a plain string, so no runtime URL/fetch is
    // needed: the artwork travels with the plugin and works offline.
    const CSS = "__SOFT_FOCUS_CSS__";
    const TOKENS = __SOFT_FOCUS_TOKENS__;

    /**
     * A zero-footprint sentinel in the frame-wide overlay slot. The <style> is
     * scoped through :has([data-dsh-soft-focus]) and disappears with this node
     * when the plugin is disabled or the session shuts down.
     */
    function SoftFocusScrapbook() {
      return h(
        'div',
        {
          'data-dsh-soft-focus': '',
          'aria-hidden': 'true',
          style: {
            position: 'fixed',
            inset: '0 auto auto 0',
            width: 0,
            height: 0,
            overflow: 'visible',
            pointerEvents: 'none',
          },
        },
        h('style', { 'data-dsh-soft-focus-style': '' }, CSS),
      );
    }

    return {
      inject: ['slots', 'theme'],
      apply(ctx) {
        // The override is a scoped layer: disabling the plugin restores the
        // user's previous palette, and user/system dark mode stays reactive.
        ctx.effect(
          () => ctx.theme.overrideTokens('dsh-theme-soft-focus', TOKENS),
          'Soft Focus: cream-and-wine palette',
        );

        // shell.overlay spans the whole app frame (sidebar + conversation,
        // lightbox and settings included) and is independent of the route.
        ctx.slots.inject('shell.overlay', () =>
          ctx.slots.register(
            {
              name: 'shell.overlay',
              id: 'soft-focus.scrapbook',
              order: 40,
              label: 'Soft Focus scrapbook background',
            },
            SoftFocusScrapbook,
          ),
        );
      },
    };
  },
});
