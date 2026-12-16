# Veyra / Meridian 38

A fictional single-product watch boutique built with HTML, CSS 3D transforms and vanilla JavaScript.

![Desktop](veyra-1440.png)

[Mobile layout](veyra-390.png)

Open index.html directly. Drag the watch horizontally, use the arrows or focus the preview and press Home to reset. Choose among 12 dial and strap combinations. The shopping bag groups matching variants and persists in local storage when available. Checkout only clears the demo bag. No payments or customer data are handled.

The layered watch illustration uses CSS gradients and generated markers. Rotation is limited to the front and side views.

## Browser checks

Install Playwright and Pillow with pip and provide Chromium at /usr/bin/chromium. Run python test.py from this directory. The test renders the local HTML through a mocked origin, exercises all combinations, checks subtotal and cart persistence, and captures mobile and desktop screenshots.
