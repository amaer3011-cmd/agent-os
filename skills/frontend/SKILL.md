---
name: frontend
description: Build fast, accessible web interfaces with semantic markup, resilient state, and measured performance.
---

# Frontend

## When to use

Web pages, components, forms, client-side state, or performance work.

## Workflow

1. Semantic HTML first; add JavaScript only where interaction requires it.
2. Every interactive element works with keyboard and has a visible focus state.
3. Handle loading, empty, error, and offline states for every data view.
4. Keep state in one obvious place; derive, do not duplicate.
5. Images sized and compressed; fonts subset; defer non-critical scripts.
6. Test at 360px width and on a slow network profile before shipping.
7. Measure: largest contentful paint, layout shift, bundle size. Fix the worst.

## Checklist

- [ ] Semantic markup, labels on all inputs, alt text on meaningful images
- [ ] Keyboard navigation and focus states work
- [ ] All data states rendered (loading / empty / error / success)
- [ ] Mobile width and slow-network check passed
- [ ] No console errors; performance measured, not assumed
