<!DOCTYPE html>
<html lang="es">

<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Derechos · Son tuyos. Defiéndelos.</title>
  <style>
    /* =========================================================
   FUENTE
   ========================================================= */
    @font-face {
      font-family: "Geist Pixel";
      src: url("assets/geist-pixel.ttf") format("truetype");
      font-weight: 400;
      font-style: normal;
      font-display: swap;
    }

    /* =========================================================
   VARIABLES
   El diseño de Figma mide 424px de ancho. Todo se escala con
   --px (1px del diseño), así se ve igual en cualquier teléfono.
   ========================================================= */
    :root {
      --app-w: min(100vw, 440px);
      /* ancho máximo de la "pantalla" */
      --app-x: calc((100vw - var(--app-w)) / 2);
      /* centrado en pantallas grandes */
      --px: calc(1rem / 16);
      /* 1px del diseño */
      --header-h: calc(84 * var(--px));

      --black: #000;
      --white: #fff;
      --ink: #111;
      --ink-soft: #5c525b;
      --mint: #91edde;
      --mint-fade: #fbfefd;
      --purple: #6750a4;
      --purple-soft: #eaddff;

      --font: "Geist Pixel", ui-monospace, "SFMono-Regular", Menlo, monospace;
      --ease-out: cubic-bezier(.2, .8, .2, 1);
    }

    html {
      font-size: calc(var(--app-w) / 26.5);
    }

    /* 1rem = 16px del diseño */

    *,
    *::before,
    *::after {
      box-sizing: border-box;
    }

    html,
    body {
      margin: 0;
      height: 100%;
    }

    body {
      overflow: hidden;
      background: #111;
      font-family: var(--font);
      font-variation-settings: "ELSH" 0;
      /* estilo Regular de Geist Pixel */
      color: var(--ink);
      -webkit-font-smoothing: antialiased;
      -webkit-tap-highlight-color: transparent;
    }

    button {
      font: inherit;
      color: inherit;
      background: none;
      border: 0;
      padding: 0;
      cursor: pointer;
    }

    img {
      display: block;
      max-width: 100%;
    }

    [hidden] {
      display: none !important;
    }

    /* Contenedor principal: una columna tipo teléfono */
    .app {
      position: fixed;
      top: 0;
      bottom: 0;
      left: var(--app-x);
      width: var(--app-w);
      overflow: hidden;
      background: var(--white);
    }

    /* =========================================================
   HEADER
   ========================================================= */
    .header {
      position: absolute;
      inset: 0 0 auto 0;
      height: var(--header-h);
      background: var(--black);
      display: flex;
      align-items: center;
      justify-content: space-between;
      z-index: 60;
    }

    .menu-btn {
      width: calc(64 * var(--px));
      height: var(--header-h);
      margin-left: calc(12 * var(--px));
      display: grid;
      place-items: center;
    }

    .menu-btn .icon {
      grid-area: 1 / 1;
      width: calc(44 * var(--px));
      height: calc(44 * var(--px));
      transition: opacity .25s, transform .35s var(--ease-out);
    }

    /* El hamburger es una máscara para poder cambiarle el color por sección */
    .menu-btn .icon-burger {
      background: var(--menu-color, var(--mint));
      -webkit-mask: url("assets/Menu.png") center / contain no-repeat;
      mask: url("assets/Menu.png") center / contain no-repeat;
      transition: opacity .25s, transform .35s var(--ease-out), background-color .4s;
    }

    .menu-btn .icon-close {
      opacity: 0;
      transform: rotate(-90deg) scale(.6);
    }

    .menu-btn.is-open .icon-burger {
      opacity: 0;
      transform: rotate(90deg) scale(.6);
    }

    .menu-btn.is-open .icon-close {
      opacity: 1;
      transform: none;
    }

    .logo-btn {
      height: 100%;
    }

    .logo-btn img {
      height: 100%;
      width: auto;
    }

    /* =========================================================
   LANDING
   ========================================================= */
    .landing {
      position: absolute;
      inset: 0;
      padding-top: var(--header-h);
      overflow-y: auto;
      overscroll-behavior: contain;
      background: linear-gradient(to bottom,
          var(--mint) 0%, var(--mint) 30%, #c9f7ef 65%, var(--mint-fade) 100%);
    }

    .landing-title {
      margin: calc(46 * var(--px)) calc(34 * var(--px)) 0;
      text-align: center;
      font-weight: 400;
      font-size: calc(27 * var(--px));
      line-height: 1.38;
    }

    .collage {
      position: relative;
      width: 100%;
      height: calc(640 * var(--px));
      margin-top: calc(-22 * var(--px));
    }

    .collage-item {
      position: absolute;
      left: calc(var(--x) * var(--px));
      top: calc(var(--y) * var(--px));
      width: calc(var(--w) * var(--px));
      transition: transform .3s var(--ease-out), filter .3s;
      animation: pop-in .6s var(--ease-out) both;
      animation-delay: calc(var(--i) * 70ms + 150ms);
    }

    .collage-item img {
      width: 100%;
      height: auto;
      pointer-events: none;
    }

    .collage-item:hover,
    .collage-item:focus-visible {
      transform: scale(1.04);
      z-index: 5;
      filter: drop-shadow(0 6px 10px rgba(0, 0, 0, 0.57));
    }

    .collage-item:active {
      transform: scale(.97);
    }

    .collage-item:focus-visible {
      outline: 3px solid var(--ink);
      outline-offset: 2px;
      border-radius: 30%;
    }

    @keyframes pop-in {
      from {
        opacity: 0;
        transform: translateY(16px) scale(.94);
      }

      to {
        opacity: 1;
        transform: none;
      }
    }

    /* =========================================================
   NAVEGACIÓN (columnas que suben)
   ========================================================= */
    .nav {
      position: absolute;
      top: var(--header-h);
      left: 0;
      right: 0;
      bottom: 0;
      z-index: 50;
      overflow: hidden;
      visibility: hidden;
      pointer-events: none;
      /* espera a que bajen las columnas antes de ocultarse */
      transition: visibility 0s linear 900ms;
    }

    .nav.is-open {
      visibility: visible;
      pointer-events: auto;
      transition-delay: 0s;
    }

    .nav-columns {
      position: absolute;
      inset: 0;
      display: flex;
    }

    .nav-col {
      flex: 1 1 0;
      min-width: 0;
      background: var(--c);
      display: flex;
      flex-direction: column;
      align-items: center;
      padding-top: calc(6 * var(--px));
      transform: translateY(100%);
      /* bajan de izquierda a derecha al cerrar */
      transition: transform .45s cubic-bezier(.55, 0, .7, .2);
      transition-delay: calc(var(--i) * 50ms);
    }

    .nav.is-open .nav-col {
      transform: translateY(0);
      /* suben de izquierda a derecha al abrir */
      transition: transform .55s var(--ease-out);
      transition-delay: calc(var(--i) * 70ms);
    }

    .nav-col img {
      width: calc(46 * var(--px));
      height: calc(46 * var(--px));
      flex: none;
    }

    .nav-col span {
      margin-top: calc(10 * var(--px));
      writing-mode: vertical-rl;
      transform: rotate(180deg);
      /* se lee de abajo hacia arriba */
      font-size: calc(20 * var(--px));
      color: var(--ink-soft);
      white-space: nowrap;
      line-height: 1;
    }

    .nav-col:active {
      filter: brightness(.95);
    }

    .nav-about {
      position: absolute;
      left: 0;
      right: 0;
      bottom: 0;
      height: calc(72 * var(--px));
      background: var(--white);
      display: flex;
      align-items: center;
      gap: calc(28 * var(--px));
      padding-left: calc(46 * var(--px));
      font-size: calc(20 * var(--px));
      color: var(--ink-soft);
      transform: translateY(100%);
      transition: transform .3s cubic-bezier(.55, 0, .7, .2);
    }

    .nav.is-open .nav-about {
      transform: translateY(0);
      transition: transform .45s var(--ease-out) 480ms;
    }

    .nav-about img {
      width: calc(46 * var(--px));
      height: calc(46 * var(--px));
    }

    /* =========================================================
   SECCIÓN DE CADA DERECHO
   ========================================================= */
    .section-view {
      position: absolute;
      top: var(--header-h);
      left: 0;
      right: 0;
      bottom: 0;
      z-index: 40;
      overflow-y: auto;
      overscroll-behavior: contain;
      background: linear-gradient(to bottom, var(--white) 0%, var(--accent) 100%);
      background-attachment: local;
      opacity: 0;
      visibility: hidden;
      transform: translateY(24px);
      transition: opacity .35s, transform .45s var(--ease-out), visibility 0s linear .45s;
    }

    .section-view.is-visible {
      opacity: 1;
      visibility: visible;
      transform: none;
      transition: opacity .35s, transform .45s var(--ease-out), visibility 0s;
    }

    .section-inner {
      min-height: 100%;
      padding: calc(56 * var(--px)) calc(44 * var(--px)) calc(48 * var(--px));
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    .section-inner.slide-next {
      animation: slide-next .4s var(--ease-out);
    }

    .section-inner.slide-prev {
      animation: slide-prev .4s var(--ease-out);
    }

    @keyframes slide-next {
      from {
        opacity: 0;
        transform: translateX(40px);
      }

      to {
        opacity: 1;
        transform: none;
      }
    }

    @keyframes slide-prev {
      from {
        opacity: 0;
        transform: translateX(-40px);
      }

      to {
        opacity: 1;
        transform: none;
      }
    }

    .section-title {
      margin: 0 calc(-30 * var(--px)) calc(28 * var(--px));
      text-align: center;
      font-weight: 400;
      font-size: calc(22 * var(--px));
      line-height: 1.3;
    }

    /* --- Tarjeta con giro --- */
    .card {
      width: 100%;
      perspective: 1400px;
    }

    .card-inner {
      display: grid;
      align-items: start;
      height: var(--card-h, auto);
      transform-style: preserve-3d;
      transition: transform .75s var(--ease-out), height .5s var(--ease-out);
    }

    .card.is-flipped .card-inner {
      transform: rotateY(180deg);
    }

    .face {
      grid-area: 1 / 1;
      background: var(--white);
      border-radius: calc(38 * var(--px));
      padding: calc(24 * var(--px)) calc(18 * var(--px)) calc(30 * var(--px));
      -webkit-backface-visibility: hidden;
      backface-visibility: hidden;
    }

    .face.back {
      transform: rotateY(180deg);
    }

    .card.is-flipped .face.front,
    .card:not(.is-flipped) .face.back {
      pointer-events: none;
    }

    /* La cara de espaldas se oculta a mitad del giro, así nada
       (botones, flechas) se ve al revés a través de la otra cara. */
    .face {
      transition: visibility 0s linear .3s;
    }

    .card.is-flipped .face.front,
    .card:not(.is-flipped) .face.back {
      visibility: hidden;
    }


    /* El texto rodea la forma de la imagen (no solo su rectángulo) */
    .story {
      display: flex;
      align-items: center;
      gap: calc(12 * var(--px));
    }

    .story img {
      flex: 0 0 calc(122 * var(--px));
      width: calc(122 * var(--px));
      margin: 0 calc(10 * var(--px)) calc(4 * var(--px)) 0;
      shape-outside: var(--shape);
      shape-image-threshold: 0.5;
      shape-margin: calc(8 * var(--px));
    }

    .story p,
    .points li,
    .back-body p {
      margin: 0;
      font-size: calc(11.5 * var(--px));
      line-height: 1.5;
    }

    .story p {
      font-size: calc(11 * var(--px));
    }

    .points {
      margin: calc(14 * var(--px)) 0 0;
      padding-left: calc(28 * var(--px));
    }

    .points li+li {
      margin-top: calc(6 * var(--px));
    }

    .defend-btn,
    .submit-btn {
      display: block;
      margin: calc(22 * var(--px)) auto 0;
      padding: calc(10 * var(--px)) calc(16 * var(--px));
      background: var(--accent);
      color: var(--on-accent);
      border-radius: calc(14 * var(--px));
      font-size: calc(13.5 * var(--px));
      box-shadow: calc(3 * var(--px)) calc(4 * var(--px)) 0 #9b9b9b;
      transition: transform .15s, box-shadow .15s;
    }

    .defend-btn:active,
    .submit-btn:active {
      transform: translate(calc(3 * var(--px)), calc(4 * var(--px)));
      box-shadow: 0 0 0 #9b9b9b;
    }

    /* --- ¡Prepárate! desplegable --- */
    .prep {
      margin-top: calc(22 * var(--px));
    }

    .prep-toggle {
      display: flex;
      align-items: center;
      gap: calc(14 * var(--px));
      margin: 0 auto;
      font-size: calc(22 * var(--px));
    }

    .prep-toggle svg {
      width: calc(16 * var(--px));
      height: calc(16 * var(--px));
      transition: transform .3s var(--ease-out);
    }

    .prep-toggle[aria-expanded="true"] svg {
      transform: rotate(90deg);
    }

    .prep-panel {
      display: grid;
      grid-template-rows: 0fr;
      transition: grid-template-rows .4s var(--ease-out);
    }

    .prep-panel.is-open {
      grid-template-rows: 1fr;
    }

    .prep-panel>div {
      overflow: hidden;
    }

    .prep-links {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: calc(10 * var(--px));
      padding-top: calc(14 * var(--px));
      opacity: 0;
      transition: opacity .3s;
    }

    .prep-panel.is-open .prep-links {
      opacity: 1;
      transition-delay: .1s;
    }

    .prep-link {
      display: inline-flex;
      align-items: center;
      gap: calc(12 * var(--px));
      font-size: calc(14 * var(--px));
      color: var(--ink);
      text-decoration: none;
    }

    .prep-link svg {
      width: calc(26 * var(--px));
      height: calc(26 * var(--px));
    }

    .prep-link img {
      width: calc(24 * var(--px));
      height: auto;
    }

    .prep-link.is-disabled {
      opacity: .4;
      pointer-events: none;
    }

    .prep-link.pdf {
      margin-left: calc(20 * var(--px));
    }

    /* --- Parte de atrás: pregunta y respuesta --- */
    .face.back {
      display: flex;
      flex-direction: column;
      padding: calc(43 * var(--px)) calc(37 * var(--px)) calc(30 * var(--px));
    }

    /* El formulario ocupa todo el alto de la cara; el cuadro de texto
       crece para llenar el espacio que sobre. */
    .answer-form {
      flex: 1;
      display: flex;
      flex-direction: column;
    }

    .question {
      font-size: calc(15 * var(--px));
      line-height: 1.45;
    }

    .answer {
      display: block;
      width: calc(100% - 12 * var(--px));
      flex: 1 0 auto;
      min-height: calc(219 * var(--px));
      margin: calc(29 * var(--px)) auto 0;
      padding: calc(18 * var(--px)) calc(22 * var(--px));
      background: #f4f4f4;
      border: 1px solid #9a9a9a;
      border-radius: calc(20 * var(--px));
      font-family: var(--font);
      font-variation-settings: "ELSH" 0;
      font-size: max(16px, calc(14 * var(--px)));   /* 16px evita el zoom en iPhone */
      line-height: 1.45;
      color: var(--ink);
      resize: none;
      outline: none;
      transition: border-color .2s, box-shadow .2s;
    }

    .answer::placeholder {
      color: #9a9a9a;
    }

    .answer:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 35%, transparent);
    }

    .answer.is-empty {
      animation: shake .4s;
    }

    @keyframes shake {
      20%, 60% { transform: translateX(-6px); }
      40%, 80% { transform: translateX(6px); }
    }

    /* --- Contestaciones de otros (después de someter) --- */
    .results {
      flex: 1;
      display: flex;
      flex-direction: column;
      animation: fade-in .45s var(--ease-out);
    }

    @keyframes fade-in {
      from { opacity: 0; transform: translateY(8px); }
      to   { opacity: 1; transform: none; }
    }

    .results-title {
      margin: calc(-6 * var(--px)) calc(-14 * var(--px)) calc(16 * var(--px));
      text-align: center;
      font-weight: 400;
      font-size: calc(17 * var(--px));
      line-height: 1.3;
    }

    .results-intro {
      margin: 0 0 calc(12 * var(--px));
      font-size: calc(10.5 * var(--px));
      line-height: 1.5;
      text-align: center;
    }

    .results-intro + .results-intro {
      margin-bottom: calc(20 * var(--px));
    }

    .replies {
      list-style: none;
      margin: 0 calc(-14 * var(--px));
      padding: 0;
    }

    .reply {
      display: flex;
      align-items: center;
      gap: calc(16 * var(--px));
      padding: calc(8 * var(--px)) 0;
    }

    .replies li + li {
      margin-top: calc(12 * var(--px));
    }

    .reply p {
      flex: 1;
      margin: 0;
      font-size: calc(12.5 * var(--px));
      line-height: 1.4;
      text-align: right;
    }

    /* Filas alternadas: texto a la izquierda, cuadrito a la derecha */
    .replies li:nth-child(even) .reply {
      flex-direction: row-reverse;
    }

    .replies li:nth-child(even) .reply p {
      text-align: left;
    }

    .like {
      flex: none;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: calc(4 * var(--px));
      min-width: calc(30 * var(--px));
      color: var(--ink);
    }

    .like svg {
      width: calc(29 * var(--px));
      height: calc(29 * var(--px));
      overflow: visible;
    }

    .like svg path,
    .like svg rect {
      fill: none;
      stroke: currentColor;
      stroke-width: 1.9;
      stroke-linejoin: round;
      transition: fill .2s;
    }

    .like[aria-pressed="true"] svg path,
    .like[aria-pressed="true"] svg rect {
      fill: var(--accent);
    }

    .like.pop svg {
      animation: pop .35s var(--ease-out);
    }

    @keyframes pop {
      40% { transform: scale(1.3) rotate(-8deg); }
      100% { transform: none; }
    }

    .like-count {
      font-size: calc(11 * var(--px));
      font-variant-numeric: tabular-nums;
    }

    .like:focus-visible {
      outline: 2px solid var(--ink);
      outline-offset: 3px;
      border-radius: 6px;
    }

    .avatar {
      flex: none;
      width: calc(40 * var(--px));
      height: calc(40 * var(--px));
      border-radius: 50%;
      overflow: hidden;
      background: var(--purple-soft);
      color: var(--purple);
    }

    .avatar img,
    .avatar svg {
      width: 100%;
      height: 100%;
      object-fit: cover;
    }

    .results-actions {
      display: flex;
      justify-content: center;
      gap: calc(24 * var(--px));
      margin: auto calc(-14 * var(--px)) 0;   /* botones al fondo de la tarjeta */
      padding-top: calc(24 * var(--px));
    }

    .pill-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: calc(10 * var(--px));
      width: calc(130 * var(--px));
      padding: calc(11 * var(--px)) calc(10 * var(--px));
      background: var(--accent);
      color: var(--on-accent);
      border-radius: calc(13 * var(--px));
      font-size: calc(13.5 * var(--px));
      box-shadow: calc(3 * var(--px)) calc(4 * var(--px)) 0 #9b9b9b;
      transition: transform .15s, box-shadow .15s;
    }

    .pill-btn:active {
      transform: translate(calc(3 * var(--px)), calc(4 * var(--px)));
      box-shadow: 0 0 0 #9b9b9b;
    }

    .pill-btn svg {
      width: calc(20 * var(--px));
      height: calc(20 * var(--px));
    }

    .submit-btn {
      width: calc(197 * var(--px));
      margin-top: calc(21 * var(--px));
      padding: calc(11 * var(--px)) calc(12 * var(--px));
      border-radius: calc(13 * var(--px));
    }

    .back-body p+p {
      margin-top: calc(10 * var(--px));
    }

    /* --- Flechas --- */
    .section-arrows {
      display: flex;
      gap: calc(32 * var(--px));
      margin-top: calc(18 * var(--px));
    }

    .arrow-btn {
      width: calc(48 * var(--px));
      height: calc(48 * var(--px));
      color: var(--arrow-color, #fff);
      transition: transform .15s;
    }

    .arrow-btn:active {
      transform: scale(.9);
    }

    .arrow-btn svg {
      width: 100%;
      height: 100%;
    }

    /* =========================================================
   SOBRE NOSOTROS (placeholder)
   ========================================================= */
    .about-view {
      --accent: var(--mint);
      --on-accent: var(--ink);
    }

    /* =========================================================
   VIDEO
   ========================================================= */
    .video-modal {
      position: fixed;
      inset: 0;
      z-index: 100;
      background: #000;
      display: grid;
      place-items: center;
      opacity: 0;
      visibility: hidden;
      transition: opacity .3s, visibility 0s linear .3s;
    }

    .video-modal.is-open {
      opacity: 1;
      visibility: visible;
      transition: opacity .3s;
    }

    .video-frame {
      width: min(100vw, calc(100vh * 16 / 9));
      aspect-ratio: 16 / 9;
    }

    .video-frame iframe {
      width: 100%;
      height: 100%;
      border: 0;
      display: block;
    }

    .video-empty {
      color: #fff;
      font-size: 18px;
      text-align: center;
      padding: 24px;
    }

    .video-close {
      position: absolute;
      top: 12px;
      right: 12px;
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: rgba(255, 255, 255, .15);
      display: grid;
      place-items: center;
      z-index: 2;
    }

    .video-close img {
      width: 22px;
      height: 22px;
    }

    .rotate-prompt {
      position: absolute;
      inset: 0;
      display: none;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 22px;
      padding: 32px;
      background: #000;
      color: #fff;
      text-align: center;
      font-size: 20px;
      line-height: 1.4;
    }

    .rotate-prompt svg {
      width: 84px;
      height: 84px;
      animation: tilt 2.4s ease-in-out infinite;
    }

    @keyframes tilt {

      0%,
      25% {
        transform: rotate(0deg);
      }

      50%,
      80% {
        transform: rotate(-90deg);
      }

      100% {
        transform: rotate(0deg);
      }
    }

    .rotate-skip {
      margin-top: 6px;
      padding: 10px 18px;
      border: 1px solid rgba(255, 255, 255, .6);
      border-radius: 12px;
      font-size: 15px;
    }

    @media (orientation: portrait) {
      .video-modal.has-video:not(.skip-rotate) .rotate-prompt {
        display: flex;
      }
    }

    @media (prefers-reduced-motion: reduce) {

      *,
      *::before,
      *::after {
        animation-duration: .01ms !important;
        transition-duration: .01ms !important;
        transition-delay: 0s !important;
      }
    }
  </style>
</head>

<body>

  <div class="app" id="app">

    <!-- HEADER -->
    <header class="header">
      <button class="menu-btn" id="menuBtn" aria-label="Abrir menú" aria-expanded="false" aria-controls="nav">
        <span class="icon icon-burger"></span>
        <img class="icon icon-close" src="assets/close.png" alt="">
      </button>
      <button class="logo-btn" id="logoBtn" aria-label="Ir al inicio">
        <img src="assets/header-derechos-blackandwhite 1.png" alt="Derechos. Son tuyos. Defiéndelos.">
      </button>
    </header>

    <!-- LANDING -->
    <main class="landing" id="landing">
      <h1 class="landing-title">¿Alguna vez te ha ocurrido alguno de estos escenarios?</h1>
      <div class="collage" id="collage"></div>
    </main>

    <!-- SECCIÓN (se llena con JavaScript) -->
    <section class="section-view" id="sectionView" aria-live="polite"></section>

    <!-- NAVEGACIÓN -->
    <nav class="nav" id="nav" aria-label="Derechos">
      <div class="nav-columns" id="navColumns"></div>
      <button class="nav-about" id="aboutBtn">
        <img src="assets/Group 1.png" alt="">
        Sobre Nosotros
      </button>
    </nav>

  </div>

  <!-- VIDEO -->
  <div class="video-modal" id="videoModal" role="dialog" aria-modal="true" aria-label="Video">
    <button class="video-close" id="videoClose" aria-label="Cerrar video">
      <img src="assets/close.png" alt="">
    </button>
    <div class="video-frame" id="videoFrame"></div>
    <div class="rotate-prompt">
      <svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true">
        <rect x="20" y="6" width="24" height="52" rx="5" />
        <line x1="29" y1="51" x2="35" y2="51" stroke-linecap="round" />
      </svg>
      <p style="margin:0">Gira tu teléfono de lado<br>para ver el video</p>
      <button class="rotate-skip" id="rotateSkip">Ver en vertical</button>
    </div>
  </div>

  <script>
    /* =========================================================
       CONTENIDO
       Edita aquí el texto, las imágenes y los enlaces de cada
       derecho. El orden es el mismo de las columnas del menú.
       - imagen:  la imagen de la sección y del collage
       - pdf:     enlace al PDF (deja "" si aún no existe)
       - video:   enlace de YouTube (watch, youtu.be o shorts)
       - pregunta: la pregunta de la parte de atrás de la tarjeta
       - respuestas: contestaciones de otros, cada una con su número de
                   "likes" inicial; se muestran 3 al azar
       ========================================================= */
    const LOREM = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea.";

    const DERECHOS = [
      {
        id: "derechos",
        titulo: "Derecho a tener Derechos",
        color: "#cc5452",
        icono: "assets/background.png",
        imagen: "assets/derecho_ derechos.png",
        texto: "La universidad será un centro formativo donde tendrás el derecho a la libertad de pensamiento. Todos los estudiantes sin excepción pueden reclamar sus derechos y exigir que sean protegidos.",
        puntos: ["Toda persona tiene derechos humanos sin importar su raza, sexo, condición social, estado migratorio, creencias, orientación sexual e identidad de género."],
        pdf: "https://espaciosabiertos.org/wp-content/uploads/Derecho-FINAL.pdf",
        video: "https://youtu.be/rMizWVmnEZA?si=zS3v2AwjC_4AIqLw",
        pregunta: "¿Crees que en tu comunidad las personas conocen sus derechos o sienten que los tienen? ¿Por qué sí o por qué no?",
        respuestas: [
          { texto: "No mucho. La mayoría solo se entera de sus derechos cuando ya tiene un problema.", likes: 0 },
          { texto: "Algunos sí, sobre todo los que estudiaron, pero los mayores casi no.", likes: 0 },
          { texto: "Sienten que los tienen, pero no saben cómo reclamarlos.", likes: 0 },
          { texto: "No, mucha gente piensa que quejarse no sirve de nada.", likes: 0 },
          { texto: "Sí, en mi comunidad hay líderes que nos orientan y nos ayudan.", likes: 0 }
        ]
      },
      {
        id: "educacion",
        titulo: "Derecho a la Educación",
        color: "#9ed29f",
        icono: "assets/Educacion-FINAL_1 2.png",
        imagen: "assets/DERECHO_ EDUCACION.png",
        texto: "Todo el mundo merece tener una universidad accesible y barata como la Universidad de Puerto Rico. A pesar de la gran herramienta que la universidad es para los estudiantes, son muchas las veces que se ha visto la decadencia de la educación al igual que los edificios que se han visto con hongo en los techos y en las paredes. El derecho a la Educación también significa poder recibir una Educación digna.",
        puntos: ["Toda persona tiene derecho a la educación.", "La educación debe ser gratuita.", "El acceso a los estudios superiores será igual para todos."],
        pdf: "https://espaciosabiertos.org/wp-content/uploads/Educacion-FINAL.pdf",
        video: "https://youtu.be/fMN7G4piQV0?si=DhVWoxhDssMz8-j1",
        pregunta: "¿Crees que las escuelas en Puerto Rico proveen una educación plena? ¿Por qué sí o por qué no?",
        respuestas: [
          { texto: "No del todo. En mi escuela faltaban maestros y materiales.", likes: 0 },
          { texto: "Depende de la escuela. Algunas son muy buenas y otras están olvidadas.", likes: 0 },
          { texto: "Sí, tuve maestros que me prepararon bien para la universidad.", likes: 0 },
          { texto: "No, se enfocan en pasar exámenes y no en enseñarnos a pensar.", likes: 0 },
          { texto: "Más o menos. Aprendí lo básico, pero para el College Board tuve que estudiar por mi cuenta.", likes: 0 }
        ]
      },
      {
        id: "informacion",
        titulo: "Derecho a la Información",
        color: "#f7e992",
        icono: "assets/Informacion-FINAL_1 1.png",
        imagen: "assets/derecho_ informacion.png",
        texto: "Vas a trabajar en varias tareas y proyectos con profesores en tu vida como estudiante de la Universidad de Puerto Rico. Surgirán veces donde varios periódicos en línea y revistas donde solo puedes ver esos artículos si has hecho algún pago ante estas organizaciones. Además, se reconoce que todo estudiante tiene acceso a documentos históricos antiguos.",
        puntos: ["Todas las personas tienen derecho a conocer la información pública que está en manos del Gobierno.", "Toda persona puede pedir acceso a un documento público."],
        pdf: "https://espaciosabiertos.org/wp-content/uploads/Informacion-FINAL.pdf",
        video: "https://youtu.be/1ZD-S44Y36E?si=v5KcIke0A9F9jvhe",
        pregunta: "¿Cómo el derecho de acceso a la información se relaciona con otros derechos?",
        respuestas: [
          { texto: "Si no sabes cuáles son tus derechos, no los puedes defender.", likes: 0 },
          { texto: "Sin información no puedes votar bien ni participar en tu comunidad.", likes: 0 },
          { texto: "Se relaciona con la educación: para estudiar necesitas acceso a libros y artículos.", likes: 0 },
          { texto: "Te deja saber en qué gasta el gobierno y exigir cuentas.", likes: 0 },
          { texto: "Está conectado con la justicia, porque necesitas documentos para defenderte.", likes: 0 }
        ]
      },
      {
        id: "politica",
        titulo: "Derecho a la Participación Política",
        color: "#f17466",
        icono: "assets/Opinion-Politica-FINAL_1 1.png",
        imagen: "assets/derecho_ politica.png",
        texto: "La participación política del estudiantado ante la Universidad de Puerto Rico es una de gran importancia. Los estudiantes se reúnen para dialogar sobre los problemas que afectan la universidad y toman decisiones en comunidad.",
        puntos: ["Todas las personas tienen derecho de participar políticamente en sus comunidades.", "Toda persona tiene el derecho de ser parte de las decisiones que afectan sus vidas."],
        pdf: "https://espaciosabiertos.org/wp-content/uploads/Opinion-Politica-FINAL.pdf",
        video: "https://youtu.be/KL3BpPgW2FY?si=XluVsUuLR7twjlyx",
        pregunta: "¿Qué elementos crees que motivan a una comunidad a participar políticamente? ¿Qué factores hacen a algunas personas no querer participar?",
        respuestas: [
          { texto: "Cuando un problema les afecta directo, como un aumento en la matrícula, la gente se activa.", likes: 0 },
          { texto: "Mucha gente no participa porque siente que su voz no cambia nada.", likes: 0 },
          { texto: "Ver a tus amigos involucrados motiva. Si nadie va, uno tampoco va.", likes: 0 },
          { texto: "Algunos no participan porque trabajan y no tienen tiempo, o por miedo a meterse en problemas.", likes: 0 },
          { texto: "Estar informado motiva; la desconfianza en los políticos aleja a muchos.", likes: 0 }
        ]
      },
      {
        id: "justicia",
        titulo: "Derecho al Acceso a la Justicia",
        color: "#9bd7d3",
        icono: "assets/Acceso-Justicia-FINAL_1 1.png",
        imagen: "assets/derecho_ justicia.png",
        texto: "El acceso a la justicia es indispensable para el desarrollo social, económico y político del País.",
        puntos: ["Todas las personas tienen el derecho de utilizar herramientas para que se reconozcan y protejan sus demás derechos.", "Todas las personas tienen derecho de recibir representación legal gratuita cuando se enfrentan un proceso criminal."],
        pdf: "https://espaciosabiertos.org/wp-content/uploads/Acceso-Justicia-FINAL.pdf",
        video: "https://youtu.be/YurWptHGE5M?si=EgivyaVfGlaKtKZm",
        pregunta: "¿Cómo crees que la Justicia se pueda aplicar en el contexto de una universidad?",
        respuestas: [
          { texto: "Que si te acusan de algo, te escuchen antes de sancionarte.", likes: 0 },
          { texto: "Que las notas sean justas y puedas apelar si un profesor se equivoca.", likes: 0 },
          { texto: "Que los casos de acoso se investiguen en serio.", likes: 0 },
          { texto: "Que todos tengan las mismas oportunidades, sin importar de dónde vienen.", likes: 0 },
          { texto: "Que haya una oficina a donde ir cuando sientes que te trataron injustamente.", likes: 0 }
        ]
      },
      {
        id: "trabajo",
        titulo: "Derecho al Trabajo",
        color: "#27bab5",
        icono: "assets/Trabajo-FINAL_1 1.png",
        imagen: "assets/derecho_ trabajo.png",
        texto: "Cada uno de nosotros vamos a estudiar a universidades para prepararnos profesionalmente para algún trabajo en el futuro. ¿Te imaginas cómo sería si no pudieras conseguir un trabajo después de todos esos años que pasaste estudiando por discriminación ante tu persona? Para que esto no ocurra en un futuro, es importante saber que hay varias leyes en Puerto Rico que te protegen contra el discrimen por empleo.",
        puntos: ["Toda persona tiene derecho a seleccionar libremente su trabajo.", "Todas las personas, indistintamente de su edad, raza, género, condición social u otras clasificaciones, tienen derecho a igual paga por igual trabajo."],
        pdf: "https://espaciosabiertos.org/wp-content/uploads/Trabajo-FINAL.pdf",
        video: "https://youtu.be/p4gJn6G36VM?si=4VWoUSlrs1bOZRtM",
        pregunta: "¿Crees que la educación que se ofrece en las escuelas afecta el derecho al trabajo de las personas? ¿Por qué?",
        respuestas: [
          { texto: "Sí, sin una buena educación es más difícil conseguir un buen empleo.", likes: 0 },
          { texto: "Sí, porque muchas escuelas no enseñan cosas prácticas, como hacer un resumé.", likes: 0 },
          { texto: "No tanto. Conozco gente que aprendió trabajando y le va bien.", likes: 0 },
          { texto: "Sí. Si tu escuela no te prepara, tienes menos opciones y terminas aceptando lo que sea.", likes: 0 },
          { texto: "Afecta, pero también importan los contactos y la experiencia.", likes: 0 }
        ]
      },
      {
        id: "dignidad",
        titulo: "Derecho a la Dignidad",
        color: "#eccdd0",
        icono: "assets/Dignidad-FINAL_1 1.png",
        imagen: "assets/derecho_ dignidad.png",
        texto: "En la comunidad de la Universidad de Puerto Rico es importante que cada estudiante, profesor, alumno, persona, se traten con respeto. Todos nos debemos comportar fraternalmente los unos con los otros para poder recibirnos con dignidad.",
        puntos: ["Todos los seres humanos nacen libres e iguales en dignidad y derechos."],
        pdf: "https://espaciosabiertos.org/wp-content/uploads/Dignidad-FINAL.pdf",
        video: "https://youtu.be/yTGCsf9OpmA?si=86Q1OLr2fQRKj3sd",
        pregunta: "¿Puedes dar ejemplos específicos de atentados contra la dignidad humana?",
        respuestas: [
          { texto: "El bullying, como burlarse de alguien por cómo se ve.", likes: 0 },
          { texto: "Que te traten mal en una oficina de gobierno por tu forma de hablar o vestir.", likes: 0 },
          { texto: "Pagarle a alguien menos de lo justo por su trabajo.", likes: 0 },
          { texto: "Discriminar a alguien por su orientación sexual o su color de piel.", likes: 0 },
          { texto: "Tener que estudiar en salones con hongo y sin aire acondicionado.", likes: 0 }
        ]
      }
    ];

    /* Iconos de usuario para las contestaciones; se escoge uno al azar
       para cada una. Ejemplo: ["assets/usuario-1.png", "assets/usuario-2.png"]
       Si la lista está vacía se usa un icono genérico. */
    const AVATARES = [];

    /* Enlace del sitio. "compartir" copia SITE_URL?derecho=<id> */
    const SITE_URL = "https://derecho-a-tener-derechos-desteny.streamlit.app/";

    /* Sección con la que abre la página. app.py la llena con el
       ?derecho=... del enlace; no hace falta editarla. */
    const START_DERECHO = null;

    /* Posición de cada imagen en el collage, en píxeles del diseño de Figma (424px de ancho). */
    const COLLAGE = [
      { id: "dignidad", x: 35, y: 24.7, w: 170.3 },
      { id: "derechos", x: 184.3, y: 0, w: 217 },
      { id: "informacion", x: 34, y: 181, w: 187 },
      { id: "educacion", x: 179.7, y: 134.3, w: 237 },
      { id: "trabajo", x: 170, y: 349.7, w: 218 },
      { id: "justicia", x: 25, y: 364, w: 183 },
      { id: "politica", x: 105.7, y: 515.7, w: 264.3 }
    ];

    /* =========================================================
       ICONOS SVG
       ========================================================= */
    const ICONS = {
      prev: '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="24" r="21.5"/><path d="M34 24H14M22 15l-9 9 9 9"/></svg>',
      next: '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="24" r="21.5"/><path d="M14 24h20M26 15l9 9-9 9"/></svg>',
      share: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3.2" fill="currentColor"/><circle cx="6" cy="12" r="3.2" fill="currentColor"/><circle cx="18" cy="19" r="3.2" fill="currentColor"/><path d="M8.6 10.6l6.8-4M8.6 13.4l6.8 4" stroke="currentColor" stroke-width="2"/></svg>',
      thumb: '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="thumb-hand" d="M8.5 10.5l3.6-6.6c.3-.6 1-.9 1.6-.7 1 .3 1.6 1.3 1.4 2.3l-.6 3.4h4.3c1.3 0 2.2 1.2 1.9 2.4l-1.6 6.6c-.3 1.1-1.2 1.8-2.3 1.8H8.5z"/><rect class="thumb-cuff" x="2.5" y="10.5" width="4" height="9.7" rx="1"/></svg>',
      user: '<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="15" r="5.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M9.5 31c1.5-5 5.6-8 10.5-8s9 3 10.5 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
      triangle: '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 1.5v13L14.5 8z" fill="currentColor"/></svg>',
      download: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M10.5 2h3v9.2l3.4-3.4 2.1 2.1L12 16.9 5 9.9l2.1-2.1 3.4 3.4zM3 15h3v4h12v-4h3v7H3z"/></svg>',
      video: '<svg viewBox="0 0 28 24" aria-hidden="true"><rect x="1.5" y="2.5" width="25" height="19" rx="4" fill="none" stroke="currentColor" stroke-width="3"/><path d="M11 7.5v9l7.5-4.5z" fill="currentColor"/></svg>'
    };

    /* =========================================================
       ESTADO Y REFERENCIAS
       ========================================================= */
    const $ = (sel) => document.querySelector(sel);
    const app = $("#app");
    const menuBtn = $("#menuBtn");
    const nav = $("#nav");
    const landing = $("#landing");
    const sectionEl = $("#sectionView");
    const videoModal = $("#videoModal");
    const videoFrame = $("#videoFrame");

    const state = {
      menuOpen: false,
      current: null,    // índice del derecho abierto, o null en el landing
      view: "landing"   // "landing" | "section" | "about"
    };

    /* =========================================================
       UTILIDADES
       ========================================================= */
    function isLight(hex) {
      const n = parseInt(hex.slice(1), 16);
      const r = (n >> 16) & 255, g = (n >> 8) & 255, b = n & 255;
      return (0.299 * r + 0.587 * g + 0.114 * b) / 255 > 0.8;
    }

    function youtubeId(url) {
      if (!url) return null;
      const m = url.match(/(?:youtu\.be\/|youtube(?:-nocookie)?\.com\/(?:watch\?(?:.*&)?v=|embed\/|shorts\/|live\/))([\w-]{11})/);
      return m ? m[1] : null;
    }

    function setAccent(color) {
      app.style.setProperty("--menu-color", color || "var(--mint)");
    }

    /* =========================================================
       CONSTRUIR LANDING Y MENÚ
       ========================================================= */
    function buildCollage() {
      const collage = $("#collage");
      COLLAGE.forEach((item, i) => {
        const index = DERECHOS.findIndex((d) => d.id === item.id);
        const d = DERECHOS[index];
        const btn = document.createElement("button");
        btn.className = "collage-item";
        btn.style.cssText = `--x:${item.x};--y:${item.y};--w:${item.w};--i:${i}`;
        btn.setAttribute("aria-label", d.titulo);
        btn.innerHTML = `<img src="${d.imagen}" alt="">`;
        btn.addEventListener("click", () => openSection(index));
        collage.appendChild(btn);
      });
    }

    function buildNav() {
      const cols = $("#navColumns");
      DERECHOS.forEach((d, i) => {
        const btn = document.createElement("button");
        btn.className = "nav-col";
        btn.style.cssText = `--c:${d.color};--i:${i}`;
        btn.innerHTML = `<img src="${d.icono}" alt=""><span>${d.titulo}</span>`;
        btn.addEventListener("click", () => {
          closeMenu();
          openSection(i);
        });
        cols.appendChild(btn);
      });
    }

    /* =========================================================
       MENÚ
       ========================================================= */
    function openMenu() {
      state.menuOpen = true;
      nav.classList.add("is-open");
      menuBtn.classList.add("is-open");
      menuBtn.setAttribute("aria-expanded", "true");
      menuBtn.setAttribute("aria-label", "Cerrar menú");
    }

    function closeMenu() {
      state.menuOpen = false;
      nav.classList.remove("is-open");
      menuBtn.classList.remove("is-open");
      menuBtn.setAttribute("aria-expanded", "false");
      menuBtn.setAttribute("aria-label", "Abrir menú");
    }

    /* =========================================================
       SECCIONES
       ========================================================= */
    function sectionTemplate(d) {
      const pdfAttrs = d.pdf
        ? `href="${d.pdf}" target="_blank" rel="noopener" download`
        : `href="#" aria-disabled="true"`;
      return `
    <div class="section-inner">
      <h2 class="section-title">${d.titulo}</h2>

      <div class="card" id="card">
        <div class="card-inner">

          <article class="face front">
            <div class="story">
              <img src="${d.imagen}" alt="" style="--shape: url('${d.imagen}')">
              <p>${d.texto}</p>
            </div>
            <ul class="points">
              ${d.puntos.map((p) => `<li>${p}</li>`).join("")}
            </ul>
            <button class="defend-btn" data-action="flip">¿Sabes cómo defenderte?</button>

            <div class="prep">
              <button class="prep-toggle" data-action="prep" aria-expanded="false" aria-controls="prepPanel">
                ${ICONS.triangle}<span>¡Prepárate!</span>
              </button>
              <div class="prep-panel" id="prepPanel">
                <div>
                  <div class="prep-links">
                    <a class="prep-link pdf ${d.pdf ? "" : "is-disabled"}" ${pdfAttrs}>
                      <img src="assets/Download.png" alt=""><span>PDF</span>
                    </a>
                    <button class="prep-link" data-action="video">
                      <span>Video</span>${ICONS.video}
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </article>

          <!-- PARTE DE ATRÁS: la respuesta no se guarda en ningún lugar -->
          <article class="face back">
            <form class="answer-form">
              <label class="question" for="answer">${d.pregunta}</label>
              <textarea class="answer" id="answer" placeholder="Escribe aquí tu contestación…"></textarea>
              <button type="button" class="submit-btn" data-action="submit">Someter</button>
            </form>

            <div class="results" hidden>
              <h3 class="results-title">¡Gracias por tu respuesta!</h3>
              <p class="results-intro">Presiona el botón de “like” en las contestaciones de otros participantes que concuerdan con tu opinión.</p>
              <p class="results-intro">Pregunta previa: ${d.pregunta}</p>
              <ul class="replies"></ul>
              <div class="results-actions">
                <button type="button" class="pill-btn" data-action="flip">voltear</button>
                <button type="button" class="pill-btn" data-action="share">${ICONS.share}<span>compartir</span></button>
              </div>
            </div>
          </article>

        </div>
      </div>

      <div class="section-arrows">
        <button class="arrow-btn" data-action="prev" aria-label="Derecho anterior">${ICONS.prev}</button>
        <button class="arrow-btn" data-action="next" aria-label="Derecho siguiente">${ICONS.next}</button>
      </div>
    </div>`;
    }

    function openSection(index, direction) {
      const d = DERECHOS[index];
      const alreadyOpen = state.view === "section";
      state.current = index;
      state.view = "section";

      sectionEl.classList.remove("about-view");
      sectionEl.style.setProperty("--accent", d.color);
      sectionEl.style.setProperty("--on-accent", "#111");
      sectionEl.style.setProperty("--arrow-color", isLight(d.color) ? "var(--ink-soft)" : "#fff");
      sectionEl.innerHTML = sectionTemplate(d);
      sectionEl.scrollTop = 0;
      cardObserver.disconnect();
      sectionEl.querySelectorAll(".face").forEach((f) => cardObserver.observe(f));

      if (alreadyOpen && direction) {
        sectionEl.querySelector(".section-inner").classList.add(direction > 0 ? "slide-next" : "slide-prev");
      }
      sectionEl.classList.add("is-visible");
      setAccent(d.color);
    }

    function stepSection(direction) {
      const total = DERECHOS.length;
      const next = (state.current + direction + total) % total;   // da la vuelta
      openSection(next, direction);
    }

    function goHome() {
      closeMenu();
      state.view = "landing";
      state.current = null;
      sectionEl.classList.remove("is-visible");
      setAccent(null);
      landing.scrollTo({ top: 0, behavior: "smooth" });
    }

    function openAbout() {
      state.view = "about";
      state.current = null;
      sectionEl.classList.add("about-view");
      sectionEl.style.removeProperty("--accent");
      sectionEl.style.removeProperty("--on-accent");
      sectionEl.style.setProperty("--arrow-color", "#fff");
      sectionEl.innerHTML = `
    <div class="section-inner">
      <h2 class="section-title">Sobre Nosotros</h2>
      <div class="card"><div class="card-inner">
        <article class="face front back-body">
          <p>${LOREM}</p>
          <p>${LOREM}</p>
        </article>
      </div></div>
    </div>`;
      sectionEl.scrollTop = 0;
      sectionEl.classList.add("is-visible");
      setAccent(null);
    }

    /* La tarjeta toma la altura de la cara que se ve, así el frente
       no queda con espacio vacío cuando la parte de atrás es más alta. */
    function fitCard() {
      const card = sectionEl.querySelector(".card");
      if (!card || !card.querySelector(".face.back")) return;
      const front = card.querySelector(".face.front");
      const back = card.querySelector(".face.back");
      back.style.minHeight = front.offsetHeight + "px";   // atrás nunca es más corta que el frente
      const face = card.classList.contains("is-flipped") ? back : front;
      card.querySelector(".card-inner").style.setProperty("--card-h", face.offsetHeight + "px");
    }

    const cardObserver = new ResizeObserver(fitCard);

    function flipCard(toFront) {
      const card = sectionEl.querySelector(".card");
      card.classList.toggle("is-flipped", toFront ? false : undefined);
      fitCard();
      card.scrollIntoView({ behavior: "smooth", block: "nearest" });
      if (card.classList.contains("is-flipped")) {
        const answer = card.querySelector(".answer");
        setTimeout(() => { if (!answer.closest("[hidden]")) answer.focus({ preventScroll: true }); }, 750);
      } else {
        setTimeout(resetBack, 750);   // cuando termina el giro
      }
    }

    /* Baraja una copia de la lista y devuelve los primeros n */
    function pickRandom(list, n) {
      const copy = list.slice();
      for (let i = copy.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [copy[i], copy[j]] = [copy[j], copy[i]];
      }
      return copy.slice(0, n);
    }

    function avatarHTML() {
      if (!AVATARES.length) return ICONS.user;
      return `<img src="${AVATARES[Math.floor(Math.random() * AVATARES.length)]}" alt="">`;
    }

    /* Someter: la respuesta no se guarda. Se muestran 3 contestaciones de otros.
       Se usa un click normal (no el "submit" del formulario) porque Streamlit
       muestra la página en un iframe que bloquea el envío de formularios. */
    function submitAnswer(form) {
      const answer = form.querySelector(".answer");
      if (!answer.value.trim()) {
        answer.classList.remove("is-empty");
        void answer.offsetWidth;            // reinicia la animación
        answer.classList.add("is-empty");
        answer.focus();
        return;
      }
      answer.blur();

      const d = DERECHOS[state.current];
      const results = form.nextElementSibling;
      results.querySelector(".replies").innerHTML = pickRandom(d.respuestas, 3).map((r) => `
        <li><div class="reply">
          <button type="button" class="like" data-action="like" data-likes="${r.likes}"
                  aria-pressed="false" aria-label="Me gusta">
            ${ICONS.thumb}<span class="like-count">${r.likes}</span>
          </button>
          <span class="avatar">${avatarHTML()}</span>
          <p>${r.texto}</p>
        </div></li>`).join("");
      form.hidden = true;
      results.hidden = false;
    }

    // Por si acaso: nunca dejar que el formulario intente enviarse
    sectionEl.addEventListener("submit", (e) => e.preventDefault());

    /* Like: llena el pulgar y suma 1; si se toca otra vez, lo quita.
       Solo cambia en la pantalla, no se guarda. */
    function toggleLike(btn) {
      const liked = btn.getAttribute("aria-pressed") !== "true";
      btn.setAttribute("aria-pressed", String(liked));
      btn.querySelector(".like-count").textContent = Number(btn.dataset.likes) + (liked ? 1 : 0);
      btn.classList.remove("pop");
      void btn.offsetWidth;                 // reinicia la animación
      if (liked) btn.classList.add("pop");
    }

    /* Después de voltear, la parte de atrás vuelve a mostrar la pregunta */
    function resetBack() {
      const form = sectionEl.querySelector(".answer-form");
      if (!form) return;
      form.reset();
      form.hidden = false;
      form.nextElementSibling.hidden = true;
    }

    /* compartir: copia el enlace directo a esta sección */
    async function copyLink(btn) {
      const link = `${SITE_URL}?derecho=${DERECHOS[state.current].id}`;
      let copied = false;
      try {
        await navigator.clipboard.writeText(link);
        copied = true;
      } catch (err) {
        // Respaldo para navegadores que no permiten el portapapeles
        const ta = document.createElement("textarea");
        ta.value = link;
        ta.setAttribute("readonly", "");
        ta.style.cssText = "position:fixed;top:0;left:0;opacity:0";
        document.body.appendChild(ta);
        ta.select();
        ta.setSelectionRange(0, link.length);
        try { copied = document.execCommand("copy"); } catch (e2) {}
        ta.remove();
      }
      const label = btn.querySelector("span");
      label.textContent = copied ? "¡copiado!" : "no se pudo";
      setTimeout(() => { label.textContent = "compartir"; }, 1600);
    }

    /* Clicks dentro de la sección (delegación) */
    sectionEl.addEventListener("click", (e) => {
      const el = e.target.closest("[data-action]");
      if (!el) return;
      const action = el.dataset.action;

      if (action === "flip") flipCard();
      if (action === "share") copyLink(el);
      if (action === "submit") submitAnswer(el.closest("form"));
      if (action === "like") toggleLike(el);
      if (action === "prep") {
        const panel = sectionEl.querySelector(".prep-panel");
        const open = panel.classList.toggle("is-open");
        el.setAttribute("aria-expanded", String(open));
      }
      if (action === "video") openVideo(DERECHOS[state.current].video);
      if (action === "prev") stepSection(-1);
      if (action === "next") stepSection(1);
    });

    /* =========================================================
       VIDEO
       ========================================================= */
    function openVideo(url) {
      const id = youtubeId(url);
      videoModal.classList.remove("skip-rotate");
      videoModal.classList.toggle("has-video", !!id);
      videoFrame.innerHTML = id
        ? `<iframe src="https://www.youtube.com/embed/${id}?autoplay=1&playsinline=1&rel=0"
         title="Video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen"
         referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`
        : `<p class="video-empty">El video estará disponible pronto.</p>`;
      videoModal.classList.add("is-open");
    }

    function closeVideo() {
      videoModal.classList.remove("is-open");
      setTimeout(() => { videoFrame.innerHTML = ""; }, 300);  // detiene el video
    }

    $("#videoClose").addEventListener("click", closeVideo);
    $("#rotateSkip").addEventListener("click", () => videoModal.classList.add("skip-rotate"));

    /* =========================================================
       EVENTOS GENERALES
       ========================================================= */
    menuBtn.addEventListener("click", () => (state.menuOpen ? closeMenu() : openMenu()));
    $("#logoBtn").addEventListener("click", goHome);
    $("#aboutBtn").addEventListener("click", () => { closeMenu(); openAbout(); });

    document.addEventListener("keydown", (e) => {
      if (e.key !== "Escape") return;
      if (videoModal.classList.contains("is-open")) return closeVideo();
      if (state.menuOpen) return closeMenu();
      if (state.view !== "landing") return goHome();
    });

    buildCollage();
    buildNav();

    /* Abrir la sección del enlace (?derecho=...), si hay una */
    (function openFromLink() {
      let id = START_DERECHO;
      try { id = id || new URLSearchParams(location.search).get("derecho"); } catch (err) {}
      const index = DERECHOS.findIndex((d) => d.id === id);
      if (index !== -1) openSection(index);
    })();
  </script>
</body>

</html>