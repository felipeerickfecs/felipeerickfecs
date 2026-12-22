// Gera ../escritorio.html em um arquivo só, que abre sem servidor.
import { build } from 'esbuild';
import { writeFileSync } from 'node:fs';
const r = await build({ entryPoints: ['src/App.tsx'], bundle: true, minify: true, write: false, jsx: 'automatic',
  format: 'iife', define: { 'process.env.NODE_ENV': '"production"' }, legalComments: 'inline' });
const js = r.outputFiles[0].text.replaceAll('</script', '<\\/script');
writeFileSync('../escritorio.html', `<!doctype html>
<html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Escritório dos agentes</title>
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#0a0a1a;color:#eee;font:15px system-ui}.escritorio{height:100%}</style>
<div id="root"></div><script>${js}</script></html>`);
