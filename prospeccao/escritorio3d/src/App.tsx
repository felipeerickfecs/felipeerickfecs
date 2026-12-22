import { createRoot } from 'react-dom/client';
import { useEffect, useState } from 'react';
import AgentWorkspace from './AgentWorkspace';
import type { AgentConfig } from './types';

const AGENTES: AgentConfig[] = [
  { name: 'Leads', isBoss: false, role: 'Busca empresas', color: '#4ea1ff', deskPosition: [-3, 0, -2], accessory: 'cap' },
  { name: 'Dor', isBoss: false, role: 'Entende o problema', color: '#f59e0b', deskPosition: [0, 0, -2], accessory: 'visor' },
  { name: 'Contato', isBoss: false, role: 'Mensagens', color: '#22c55e', deskPosition: [3, 0, -2], accessory: 'headset' },
  { id: 4, name: 'Felipe', role: 'Você', color: '#d4af37', isBoss: true, deskPosition: [0, 0, 2.4] },
];
const DEMO = { Felipe: 'Esperando os leads', Leads: 'Procurando empresas sem site', Dor: 'Lendo cada lead', Contato: 'Preparando mensagens' };

function App() {
  const [real, setReal] = useState(false);
  useEffect(() => {
    (window as any).__status = DEMO;
    const ler = async () => {
      try {
        const r = await fetch('dados/status.json', { cache: 'no-store' });
        if (!r.ok) return;
        const s = await r.json();
        (window as any).__status = { Leads: s.leads?.texto, Dor: s.dor?.texto, Contato: s.contato?.texto };
        setReal(true);
      } catch { /* sem servidor: fica a demonstração */ }
    };
    ler();
    const id = setInterval(ler, 3000);
    return () => clearInterval(id);
  }, []);
  return (
    <>
      <p style={{ textAlign: 'center', padding: 10 }}>
        {real ? 'Mostrando o último status gravado pelos agentes.' : 'DEMONSTRAÇÃO: os agentes ainda não estão trabalhando de verdade.'}
      </p>
      <div style={{ height: 'calc(100vh - 42px)' }}>
        <AgentWorkspace agents={AGENTES} rooms={['office']} className="escritorio" />
      </div>
    </>
  );
}
createRoot(document.getElementById('root')!).render(<App />);
