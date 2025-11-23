import React from 'react';
import { FileText, TrendingUp, AlertCircle, CheckCircle } from 'lucide-react';

const Dashboard = () => {
  const stats = [
    { label: 'Processos em Andamento', value: '12', icon: FileText, color: 'text-blue-600', bg: 'bg-blue-100' },
    { label: 'Economia Estimada', value: 'R$ 45.2k', icon: TrendingUp, color: 'text-green-600', bg: 'bg-green-100' },
    { label: 'Pendências', value: '3', icon: AlertCircle, color: 'text-orange-600', bg: 'bg-orange-100' },
    { label: 'Aprovados (Mês)', value: '8', icon: CheckCircle, color: 'text-purple-600', bg: 'bg-purple-100' },
  ];

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat, index) => (
          <div key={index} className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-500 font-medium">{stat.label}</p>
                <p className="text-2xl font-bold text-gray-900 mt-1">{stat.value}</p>
              </div>
              <div className={`p-3 rounded-lg ${stat.bg}`}>
                <stat.icon className={`w-6 h-6 ${stat.color}`} />
              </div>
            </div>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold text-gray-800 mb-4">Processos Recentes</h3>
          <div className="space-y-4">
            {[1, 2, 3].map((i) => (
              <div key={i} className="flex items-center justify-between p-4 hover:bg-gray-50 rounded-lg transition-colors border border-gray-100">
                <div>
                  <p className="font-medium text-gray-900">Aquisição de Material de Escritório</p>
                  <p className="text-sm text-gray-500">Processo 00{i}/2025 • Secretaria de Educação</p>
                </div>
                <span className="px-3 py-1 text-xs font-medium text-blue-700 bg-blue-50 rounded-full">
                  Em Análise
                </span>
              </div>
            ))}
          </div>
        </div>

        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold text-gray-800 mb-4">Ações Rápidas</h3>
          <div className="grid grid-cols-2 gap-4">
            <button className="p-4 border border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-all text-left group">
              <p className="font-medium text-gray-900 group-hover:text-blue-700">Novo DFD</p>
              <p className="text-sm text-gray-500 mt-1">Iniciar documento de formalização</p>
            </button>
            <button className="p-4 border border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-all text-left group">
              <p className="font-medium text-gray-900 group-hover:text-blue-700">Pesquisa de Preço</p>
              <p className="text-sm text-gray-500 mt-1">Consultar bases públicas</p>
            </button>
            <button className="p-4 border border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-all text-left group">
              <p className="font-medium text-gray-900 group-hover:text-blue-700">Importar Documento</p>
              <p className="text-sm text-gray-500 mt-1">Upload de PDF/DOCX</p>
            </button>
            <button className="p-4 border border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-all text-left group">
              <p className="font-medium text-gray-900 group-hover:text-blue-700">Meus Processos</p>
              <p className="text-sm text-gray-500 mt-1">Ver histórico completo</p>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
