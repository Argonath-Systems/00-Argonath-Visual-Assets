# Lord of the Rings Theme Specification

> [!abstract] Overview
> A comprehensive Middle-earth inspired visual theme that transforms the default Hytale UI into an immersive Tolkien experience. This theme overrides the base theme with parchment textures, elvish styling, and authentic LOTR aesthetics.

## Design Philosophy

### Visual Identity
- **Ancient Manuscripts**: UI elements resemble aged parchment and illuminated texts
- **Elvish Elegance**: Flowing lines, organic shapes, subtle ornament
- **Dwarven Craftsmanship**: Strong borders, metallic accents, runic details
- **Warmth & Depth**: Earth tones, candlelight ambiance, rich textures

### Inspiration Sources
- The Lord of the Rings films (Peter Jackson trilogy)
- LOTRO (Lord of the Rings Online) UI
- Medieval illuminated manuscripts
- Celtic and Norse knotwork
- Tolkien's original map illustrations

---

## Color System

### Primary Palette

```css
:root {
  /* Middle-earth Core Colors */
  --lotr-parchment: #f4e8d0;
  --lotr-parchment-dark: #d4c4a8;
  --lotr-ink: #2d241e;
  --lotr-gold: #d4a017;        /* Elven gold */
  --lotr-silver: #c0c0c0;      /* Mithril */
  --lotr-bronze: #cd7f32;      /* Dwarven metal */
  
  /* Faction Colors */
  --lotr-gondor-blue: #3a5f8f;
  --lotr-rohan-green: #5a7d4e;
  --lotr-rivendell-purple: #8b7ba8;
  --lotr-moria-gray: #4a4a4a;
  --lotr-mordor-red: #8b0000;
  --lotr-shire-yellow: #e6c35f;
  
  /* Natural Earth Tones */
  --earth-dark: #3d2f1f;
  --earth-medium: #6b5d4f;
  --earth-light: #a89885;
  --wood-dark: #4a3728;
  --wood-light: #8b6f47;
  --stone-dark: #5d5d5d;
  --stone-light: #a8a8a8;
}
```

### Background System

```css
:root {
  /* Layered Backgrounds with Texture */
  --bg-screen: linear-gradient(135deg, 
                rgba(61, 47, 31, 0.95) 0%, 
                rgba(45, 36, 30, 0.98) 100%);
  
  --bg-panel-primary: linear-gradient(to bottom,
                      rgba(244, 232, 208, 0.98) 0%,
                      rgba(212, 196, 168, 0.98) 100%);
                      
  --bg-panel-secondary: linear-gradient(to bottom,
                        rgba(212, 196, 168, 0.95) 0%,
                        rgba(191, 175, 148, 0.95) 100%);
                        
  --bg-input: rgba(255, 255, 255, 0.4);
  --bg-hover: rgba(212, 160, 23, 0.2);
  --bg-active: rgba(212, 160, 23, 0.35);
  --bg-disabled: rgba(107, 93, 79, 0.4);
  
  /* Texture Overlays (Applied via pseudo-elements) */
  --texture-parchment: url('/ui/textures/lotr/parchment.png');
  --texture-leather: url('/ui/textures/lotr/leather.png');
  --texture-stone: url('/ui/textures/lotr/stone.png');
}
```

### Border & Ornament

```css
:root {
  /* Borders with Celtic/Medieval style */
  --border-default: 3px solid rgba(212, 160, 23, 0.8);
  --border-focus: 3px solid rgba(212, 160, 23, 1);
  --border-ornate: 4px solid transparent;
  --border-subtle: 2px solid rgba(107, 93, 79, 0.5);
  --border-thick: 5px solid rgba(139, 123, 168, 0.9);
  
  /* Border Images (Ornamental frames) */
  --border-image-corner: url('/ui/textures/lotr/border-corner.png');
  --border-image-edge: url('/ui/textures/lotr/border-edge.png');
  
  /* Shadows with Candlelight Effect */
  --shadow-sm: 0 2px 4px rgba(61, 47, 31, 0.4);
  --shadow-md: 0 6px 12px rgba(45, 36, 30, 0.5);
  --shadow-lg: 0 15px 30px rgba(29, 22, 18, 0.6);
  --shadow-glow: 0 0 20px rgba(212, 160, 23, 0.7);
  --shadow-inner: inset 0 2px 8px rgba(0, 0, 0, 0.3);
}
```

---

## Typography

### Font Families

```css
:root {
  /* LOTR-Themed Fonts */
  --font-primary: 'Aniron', 'Garamond', 'Georgia', serif;
  --font-heading: 'Ringbearer', 'Cinzel', 'Trajan Pro', serif;
  --font-elvish: 'Tengwar Annatar', 'Aniron', serif;
  --font-dwarvish: 'Cirth Erebor', 'Times New Roman', serif;
  --font-body: 'IM Fell English', 'Garamond', serif;
  
  /* Special Use */
  --font-runes: 'Anglo-Saxon Runes', monospace;
  --font-manuscript: 'UncialiADFStd', 'Blackletter', serif;
}
```

### Font Sizes & Weights

```css
:root {
  /* Slightly larger for readability on parchment */
  --text-xs: 0.8rem;     /* 12.8px */
  --text-sm: 0.95rem;    /* 15.2px */
  --text-base: 1.05rem;  /* 16.8px */
  --text-lg: 1.2rem;     /* 19.2px */
  --text-xl: 1.4rem;     /* 22.4px */
  --text-2xl: 1.7rem;    /* 27.2px */
  --text-3xl: 2.1rem;    /* 33.6px */
  --text-4xl: 2.6rem;    /* 41.6px */
  
  /* Medieval manuscript style weights */
  --font-light: 300;
  --font-normal: 400;
  --font-medium: 500;
  --font-semibold: 600;
  --font-bold: 700;
  --font-black: 900;
  
  /* Line Heights (More generous for medieval style) */
  --leading-tight: 1.3;
  --leading-normal: 1.6;
  --leading-relaxed: 1.9;
}
```

### Text Styles

```css
.lotr-heading-1 {
  font-family: var(--font-heading);
  font-size: var(--text-4xl);
  font-weight: var(--font-black);
  line-height: var(--leading-tight);
  color: var(--lotr-ink);
  text-shadow: 2px 2px 0px rgba(212, 160, 23, 0.3),
               3px 3px 4px rgba(0, 0, 0, 0.2);
  letter-spacing: 2px;
  text-transform: uppercase;
}

.lotr-heading-2 {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-bold);
  line-height: var(--leading-tight);
  color: var(--earth-dark);
  text-shadow: 1px 1px 2px rgba(212, 160, 23, 0.2);
  letter-spacing: 1.5px;
}

.lotr-body-text {
  font-family: var(--font-body);
  font-size: var(--text-base);
  font-weight: var(--font-normal);
  line-height: var(--leading-relaxed);
  color: var(--lotr-ink);
  text-align: justify;  /* Manuscript style */
}

.lotr-caption {
  font-family: var(--font-body);
  font-size: var(--text-sm);
  font-weight: var(--font-light);
  font-style: italic;
  line-height: var(--leading-normal);
  color: var(--earth-medium);
}

.lotr-elvish-text {
  font-family: var(--font-elvish);
  font-size: var(--text-lg);
  color: var(--lotr-rivendell-purple);
  letter-spacing: 3px;
}

.lotr-dwarvish-text {
  font-family: var(--font-dwarvish);
  font-size: var(--text-base);
  color: var(--stone-dark);
  font-weight: var(--font-bold);
}

/* Drop Cap (First letter of paragraphs) */
.lotr-drop-cap::first-letter {
  font-family: var(--font-manuscript);
  font-size: 3.5em;
  float: left;
  line-height: 0.8;
  margin: 0.1em 0.1em 0 0;
  color: var(--lotr-gold);
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
}
```

---

## Component Styles

### Buttons

```css
.lotr-btn-primary {
  background: linear-gradient(to bottom, 
              #d4a017 0%, 
              #b8860b 50%, 
              #9a7309 100%);
  color: var(--lotr-ink);
  border: var(--border-default);
  border-radius: 6px;
  padding: var(--spacing-4) var(--spacing-8);
  font-family: var(--font-heading);
  font-size: var(--text-base);
  font-weight: var(--font-bold);
  letter-spacing: 1px;
  box-shadow: var(--shadow-md), 
              inset 0 1px 0 rgba(255, 255, 255, 0.3);
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.4);
  cursor: pointer;
  transition: all 0.3s ease;
  position: relative;
}

.lotr-btn-primary::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  border-radius: 6px;
  background: var(--texture-leather);
  opacity: 0.15;
  pointer-events: none;
}

.lotr-btn-primary:hover {
  background: linear-gradient(to bottom, 
              #e6b825 0%, 
              #d4a017 50%, 
              #b8860b 100%);
  box-shadow: var(--shadow-glow), 
              inset 0 1px 0 rgba(255, 255, 255, 0.4);
  transform: translateY(-2px);
}

.lotr-btn-secondary {
  background: linear-gradient(to bottom,
              #a89885 0%,
              #8b6f47 50%,
              #6b5d4f 100%);
  color: var(--lotr-parchment);
  border: 2px solid var(--wood-dark);
  border-radius: 6px;
  padding: var(--spacing-4) var(--spacing-6);
  font-family: var(--font-body);
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
}

.lotr-btn-secondary:hover {
  background: linear-gradient(to bottom,
              #b8a895 0%,
              #9b7f57 50%,
              #7b6d5f 100%);
  border-color: var(--lotr-bronze);
}
```

### Panels & Windows

```css
.lotr-panel-main {
  background: var(--bg-panel-primary);
  border: var(--border-ornate);
  border-image: var(--border-image-corner) 30 stretch;
  border-radius: 0;  /* Ornate borders don't use radius */
  padding: var(--spacing-10);
  box-shadow: var(--shadow-lg),
              var(--shadow-inner);
  position: relative;
}

.lotr-panel-main::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: var(--texture-parchment);
  opacity: 0.3;
  pointer-events: none;
  border-radius: inherit;
}

.lotr-panel-header {
  display: flex;
  align-items: center;
  justify-content: center;
  padding-bottom: var(--spacing-6);
  border-bottom: 3px double var(--lotr-gold);
  margin-bottom: var(--spacing-6);
  position: relative;
}

.lotr-panel-header::after {
  content: '⚔';
  position: absolute;
  left: 50%;
  bottom: -1.2rem;
  transform: translateX(-50%);
  font-size: var(--text-2xl);
  color: var(--lotr-gold);
  background: var(--bg-panel-primary);
  padding: 0 var(--spacing-4);
}

.lotr-panel-header-title {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-black);
  color: var(--lotr-ink);
  text-align: center;
  letter-spacing: 3px;
  text-transform: uppercase;
  text-shadow: 2px 2px 0 rgba(212, 160, 23, 0.3);
}

.lotr-panel-body {
  padding: var(--spacing-6) 0;
  font-family: var(--font-body);
}

.lotr-panel-footer {
  display: flex;
  justify-content: space-between;
  gap: var(--gap-lg);
  padding-top: var(--spacing-6);
  border-top: 2px solid rgba(212, 160, 23, 0.4);
  margin-top: var(--spacing-6);
}
```

### Input Fields

```css
.lotr-input-text {
  background: var(--bg-input);
  color: var(--lotr-ink);
  border: 2px solid var(--earth-medium);
  border-radius: 4px;
  padding: var(--spacing-3) var(--spacing-5);
  font-family: var(--font-body);
  font-size: var(--text-base);
  width: 100%;
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.15);
  transition: all 0.3s ease;
}

.lotr-input-text:focus {
  border: 2px solid var(--lotr-gold);
  box-shadow: 0 0 12px rgba(212, 160, 23, 0.5),
              inset 0 2px 4px rgba(0, 0, 0, 0.15);
  outline: none;
  background: rgba(255, 255, 255, 0.6);
}

.lotr-input-text::placeholder {
  color: var(--earth-medium);
  font-style: italic;
}

.lotr-input-label {
  display: block;
  margin-bottom: var(--spacing-3);
  font-family: var(--font-body);
  font-size: var(--text-sm);
  font-weight: var(--font-semibold);
  color: var(--earth-dark);
  letter-spacing: 1px;
}
```

### Scrollbars

```css
.lotr-scrollbar {
  scrollbar-width: thin;
  scrollbar-color: var(--lotr-bronze) var(--bg-panel-secondary);
}

.lotr-scrollbar::-webkit-scrollbar {
  width: 12px;
}

.lotr-scrollbar::-webkit-scrollbar-track {
  background: linear-gradient(to right,
              rgba(168, 152, 133, 0.3) 0%,
              rgba(168, 152, 133, 0.5) 50%,
              rgba(168, 152, 133, 0.3) 100%);
  border-left: 1px solid var(--earth-light);
}

.lotr-scrollbar::-webkit-scrollbar-thumb {
  background: linear-gradient(to bottom,
              var(--lotr-bronze) 0%,
              var(--wood-dark) 50%,
              var(--lotr-bronze) 100%);
  border: 2px solid var(--earth-light);
  border-radius: 6px;
}

.lotr-scrollbar::-webkit-scrollbar-thumb:hover {
  background: linear-gradient(to bottom,
              var(--lotr-gold) 0%,
              var(--lotr-bronze) 50%,
              var(--wood-dark) 100%);
}
```

### Progress Bars

```css
.lotr-progress-bar {
  width: 100%;
  height: 28px;
  background: linear-gradient(to bottom,
              rgba(107, 93, 79, 0.3) 0%,
              rgba(107, 93, 79, 0.5) 100%);
  border: 2px solid var(--wood-dark);
  border-radius: 4px;
  overflow: hidden;
  position: relative;
  box-shadow: var(--shadow-inner);
}

.lotr-progress-bar-fill {
  height: 100%;
  background: linear-gradient(to right,
              var(--lotr-gold) 0%,
              var(--lotr-gold-light) 50%,
              var(--lotr-gold) 100%);
  background-size: 40px 40px;
  background-image: 
    repeating-linear-gradient(
      45deg,
      transparent,
      transparent 10px,
      rgba(255, 255, 255, 0.1) 10px,
      rgba(255, 255, 255, 0.1) 20px
    );
  animation: progressShimmer 2s linear infinite;
  transition: width 0.5s ease;
  box-shadow: inset 0 2px 6px rgba(255, 255, 255, 0.4),
              inset 0 -2px 6px rgba(0, 0, 0, 0.3);
}

@keyframes progressShimmer {
  0% {
    background-position: 0 0;
  }
  100% {
    background-position: 40px 0;
  }
}

.lotr-progress-bar-text {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  font-family: var(--font-body);
  font-size: var(--text-sm);
  font-weight: var(--font-bold);
  color: var(--lotr-ink);
  text-shadow: 1px 1px 2px rgba(255, 255, 255, 0.8),
               -1px -1px 2px rgba(255, 255, 255, 0.8);
  letter-spacing: 1px;
}
```

### Lists & Tables

```css
.lotr-list-item {
  background: transparent;
  padding: var(--spacing-4) var(--spacing-5);
  border-bottom: 1px dashed rgba(107, 93, 79, 0.4);
  transition: all 0.3s ease;
  position: relative;
}

.lotr-list-item::before {
  content: '◆';
  position: absolute;
  left: var(--spacing-2);
  top: 50%;
  transform: translateY(-50%);
  color: var(--lotr-gold);
  font-size: var(--text-sm);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.lotr-list-item:hover {
  background: linear-gradient(to right,
              rgba(212, 160, 23, 0.15) 0%,
              rgba(212, 160, 23, 0.05) 100%);
  padding-left: var(--spacing-8);
  cursor: pointer;
}

.lotr-list-item:hover::before {
  opacity: 1;
}

.lotr-list-item-selected {
  background: linear-gradient(to right,
              rgba(212, 160, 23, 0.25) 0%,
              rgba(212, 160, 23, 0.1) 100%);
  border-left: 4px solid var(--lotr-gold);
  padding-left: var(--spacing-8);
  font-weight: var(--font-semibold);
}

.lotr-list-item-selected::before {
  opacity: 1;
  color: var(--lotr-bronze);
}

.lotr-table-header {
  background: linear-gradient(to bottom,
              rgba(139, 123, 168, 0.3) 0%,
              rgba(139, 123, 168, 0.2) 100%);
  padding: var(--spacing-4) var(--spacing-5);
  font-family: var(--font-heading);
  font-size: var(--text-sm);
  font-weight: var(--font-bold);
  color: var(--earth-dark);
  text-transform: uppercase;
  letter-spacing: 2px;
  border-bottom: 2px solid var(--lotr-gold);
}
```

### Tooltips

```css
.lotr-tooltip {
  position: absolute;
  background: var(--bg-panel-primary);
  border: 3px solid var(--lotr-gold);
  border-radius: 6px;
  padding: var(--spacing-4);
  font-family: var(--font-body);
  font-size: var(--text-sm);
  color: var(--lotr-ink);
  box-shadow: var(--shadow-lg);
  max-width: 320px;
  z-index: 9999;
  pointer-events: none;
}

.lotr-tooltip::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: var(--texture-parchment);
  opacity: 0.2;
  border-radius: 3px;
  pointer-events: none;
}

.lotr-tooltip-title {
  font-family: var(--font-heading);
  font-weight: var(--font-bold);
  color: var(--lotr-gold);
  margin-bottom: var(--spacing-3);
  font-size: var(--text-base);
  letter-spacing: 1px;
  border-bottom: 1px solid rgba(212, 160, 23, 0.3);
  padding-bottom: var(--spacing-2);
}

.lotr-tooltip-body {
  line-height: var(--leading-relaxed);
  position: relative;
  z-index: 1;
}
```

### Badges & Tags

```css
.lotr-badge {
  display: inline-block;
  padding: var(--spacing-2) var(--spacing-4);
  border-radius: 12px;
  font-family: var(--font-body);
  font-size: var(--text-xs);
  font-weight: var(--font-bold);
  text-transform: uppercase;
  letter-spacing: 1.5px;
  border: 2px solid;
  box-shadow: var(--shadow-sm);
}

.lotr-badge-gondor {
  background: linear-gradient(135deg, var(--lotr-gondor-blue) 0%, #2d4666 100%);
  border-color: var(--lotr-silver);
  color: white;
}

.lotr-badge-rohan {
  background: linear-gradient(135deg, var(--lotr-rohan-green) 0%, #4a6d3e 100%);
  border-color: var(--lotr-gold);
  color: white;
}

.lotr-badge-rivendell {
  background: linear-gradient(135deg, var(--lotr-rivendell-purple) 0%, #7b6b98 100%);
  border-color: var(--lotr-silver);
  color: white;
}

.lotr-badge-moria {
  background: linear-gradient(135deg, var(--lotr-moria-gray) 0%, #3a3a3a 100%);
  border-color: var(--stone-light);
  color: var(--lotr-parchment);
}
```

---

## Decorative Elements

### Ornamental Dividers

```css
.lotr-divider {
  height: 32px;
  background: url('/ui/textures/lotr/divider-horizontal.svg') center no-repeat;
  background-size: contain;
  margin: var(--spacing-6) 0;
  opacity: 0.6;
}

.lotr-divider-vertical {
  width: 32px;
  height: 100%;
  background: url('/ui/textures/lotr/divider-vertical.svg') center no-repeat;
  background-size: contain;
  margin: 0 var(--spacing-4);
  opacity: 0.6;
}
```

### Corner Ornaments

```css
.lotr-corner {
  position: absolute;
  width: 48px;
  height: 48px;
  background-size: contain;
  background-repeat: no-repeat;
  opacity: 0.7;
}

.lotr-corner-tl {
  top: -2px;
  left: -2px;
  background-image: url('/ui/textures/lotr/corner-tl.svg');
}

.lotr-corner-tr {
  top: -2px;
  right: -2px;
  background-image: url('/ui/textures/lotr/corner-tr.svg');
  transform: scaleX(-1);
}

.lotr-corner-bl {
  bottom: -2px;
  left: -2px;
  background-image: url('/ui/textures/lotr/corner-bl.svg');
  transform: scaleY(-1);
}

.lotr-corner-br {
  bottom: -2px;
  right: -2px;
  background-image: url('/ui/textures/lotr/corner-br.svg');
  transform: scale(-1);
}
```

### Background Patterns

```css
.lotr-pattern-knotwork {
  background-image: url('/ui/textures/lotr/pattern-celtic.png');
  background-repeat: repeat;
  background-size: 120px 120px;
  opacity: 0.05;
}

.lotr-pattern-stars {
  background-image: url('/ui/textures/lotr/pattern-stars.png');
  background-repeat: repeat;
  background-size: 80px 80px;
  opacity: 0.08;
}
```

---

## Icons & Graphics

### Quality Tiers (LOTR Themed)

```css
:root {
  --quality-common: #8b7d6b;      /* Worn Iron */
  --quality-uncommon: #7d9c65;    /* Shire Green */
  --quality-rare: #5f8faf;        /* Elven Blue */
  --quality-epic: #8b7ba8;        /* Rivendell Purple */
  --quality-legendary: #d4a017;   /* Dwarven Gold */
  --quality-artifact: #e6e6fa;    /* Mithril Silver */
}
```

### Icon Styling

```css
.lotr-icon {
  filter: drop-shadow(1px 1px 2px rgba(0, 0, 0, 0.5));
  transition: all 0.3s ease;
}

.lotr-icon:hover {
  filter: drop-shadow(0 0 8px rgba(212, 160, 23, 0.8));
  transform: scale(1.1);
}

.lotr-icon-frame {
  padding: var(--spacing-2);
  background: linear-gradient(135deg,
              var(--wood-light) 0%,
              var(--wood-dark) 100%);
  border: 2px solid var(--lotr-bronze);
  border-radius: 6px;
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.3),
              0 2px 6px rgba(0, 0, 0, 0.4);
}
```

---

## Animation & Transitions

```css
:root {
  /* Slower, more deliberate animations */
  --duration-fast: 0.2s;
  --duration-normal: 0.4s;
  --duration-slow: 0.7s;
  
  /* Organic easing */
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  --ease-in: cubic-bezier(0.55, 0.055, 0.675, 0.19);
  --ease-in-out: cubic-bezier(0.645, 0.045, 0.355, 1);
}

.lotr-fade-in {
  animation: lotrFadeIn var(--duration-slow) var(--ease-out);
}

@keyframes lotrFadeIn {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.lotr-page-turn {
  animation: pageTurn var(--duration-slow) var(--ease-in-out);
}

@keyframes pageTurn {
  0% {
    opacity: 0;
    transform: perspective(1000px) rotateY(-15deg);
  }
  100% {
    opacity: 1;
    transform: perspective(1000px) rotateY(0deg);
  }
}

.lotr-glow-pulse {
  animation: glowPulse 3s var(--ease-in-out) infinite;
}

@keyframes glowPulse {
  0%, 100% {
    box-shadow: 0 0 10px rgba(212, 160, 23, 0.5);
  }
  50% {
    box-shadow: 0 0 25px rgba(212, 160, 23, 0.9);
  }
}
```

---

## Responsive Adaptations

```css
/* Tablet */
@media (max-width: 1024px) {
  :root {
    --panel-padding: var(--spacing-6);
  }
  
  .lotr-panel-main {
    padding: var(--spacing-6);
  }
  
  .lotr-heading-1 {
    font-size: var(--text-3xl);
  }
}

/* Mobile (If supported) */
@media (max-width: 768px) {
  :root {
    --panel-padding: var(--spacing-4);
  }
  
  .lotr-panel-header-title {
    font-size: var(--text-2xl);
  }
  
  .lotr-btn-primary,
  .lotr-btn-secondary {
    width: 100%;
    margin-bottom: var(--spacing-3);
  }
}
```

---

## Accessibility Enhancements

```css
/* High contrast mode for readability */
.lotr-high-contrast {
  --lotr-parchment: #ffffff;
  --lotr-ink: #000000;
  --lotr-gold: #ffaa00;
}

/* Reduced motion */
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## Usage Example

```html
<link rel="stylesheet" href="/ui/themes/lotr-theme.css">

<div class="lotr-panel-main">
  <div class="lotr-corner lotr-corner-tl"></div>
  <div class="lotr-corner lotr-corner-tr"></div>
  <div class="lotr-corner lotr-corner-bl"></div>
  <div class="lotr-corner lotr-corner-br"></div>
  
  <div class="lotr-panel-header">
    <h1 class="lotr-panel-header-title">The Quest for Erebor</h1>
  </div>
  
  <div class="lotr-panel-body">
    <p class="lotr-body-text lotr-drop-cap">
      In a hole in the ground there lived a hobbit...
    </p>
    <div class="lotr-divider"></div>
    <div class="lotr-list-item lotr-list-item-selected">
      Speak with Gandalf the Grey
    </div>
  </div>
  
  <div class="lotr-panel-footer">
    <button class="lotr-btn-secondary">Decline</button>
    <button class="lotr-btn-primary">Accept Quest</button>
  </div>
</div>
```

---

## Asset Requirements

### Required Textures
- `parchment.png` - Aged paper texture (seamless)
- `leather.png` - Brown leather texture
- `stone.png` - Weathered stone texture
- `border-corner.svg` - Ornamental corner decorations
- `border-edge.svg` - Ornamental edge patterns
- `divider-horizontal.svg` - Decorative horizontal divider
- `divider-vertical.svg` - Decorative vertical divider
- `pattern-celtic.png` - Celtic knotwork pattern
- `pattern-stars.svg` - Elven star pattern

### Required Fonts
- Aniron (Elvish-style body font)
- Ringbearer (Title font from LOTR films)
- Tengwar Annatar (Elvish script)
- Cirth Erebor (Dwarvish runes)
- IM Fell English (Medieval manuscript font)

### Color Palette Swatches
Export as: `lotr-theme-palette.ase` for design tools

---

## HyUI Implementation Notes

### Texture Loading
```css
/* Textures must be bundled in mod resources */
--texture-parchment: url('resource://ui/textures/lotr/parchment.png');
```

### Font Loading
```css
@font-face {
  font-family: 'Aniron';
  src: url('resource://ui/fonts/aniron.ttf') format('truetype');
  font-weight: normal;
  font-style: normal;
}
```

### Performance Considerations
- Limit texture overlay opacity to reduce rendering cost
- Use CSS gradients instead of images where possible
- Cache frequently used decorative SVGs
- Limit drop shadows on large panels

---

## Theme Variants

### Dark Mode (Mordor Theme)
```css
.lotr-theme-dark {
  --lotr-parchment: #1a1410;
  --lotr-parchment-dark: #0d0a08;
  --lotr-ink: #e6d5c0;
  --lotr-gold: #ff4400;  /* Fire/lava accent */
}
```

### Light Mode (Shire Theme)
```css
.lotr-theme-light {
  --lotr-parchment: #fffef8;
  --lotr-parchment-dark: #f5f2e8;
  --lotr-gold: #e6c35f;  /* Softer gold */
}
```
