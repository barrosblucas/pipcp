import React from 'react';
import { User, Bell, Shield } from 'lucide-react';

const Settings: React.FC = () => {
  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-bold text-gray-800">Configurações</h2>

      <div className="bg-white rounded-xl shadow-sm border border-gray-100 divide-y divide-gray-100">
        <div className="p-6 flex items-start space-x-4">
          <div className="p-3 bg-blue-50 rounded-lg text-blue-600">
            <User className="w-6 h-6" />
          </div>
          <div>
            <h3 className="text-lg font-medium text-gray-900">Perfil</h3>
            <p className="text-gray-500 text-sm mt-1">Gerencie suas informações pessoais e senha.</p>
            <button className="mt-3 text-blue-600 text-sm font-medium hover:underline">Editar Perfil</button>
          </div>
        </div>

        <div className="p-6 flex items-start space-x-4">
          <div className="p-3 bg-purple-50 rounded-lg text-purple-600">
            <Bell className="w-6 h-6" />
          </div>
          <div>
            <h3 className="text-lg font-medium text-gray-900">Notificações</h3>
            <p className="text-gray-500 text-sm mt-1">Escolha como você quer ser notificado sobre atualizações nos processos.</p>
            <button className="mt-3 text-blue-600 text-sm font-medium hover:underline">Configurar Notificações</button>
          </div>
        </div>

        <div className="p-6 flex items-start space-x-4">
          <div className="p-3 bg-green-50 rounded-lg text-green-600">
            <Shield className="w-6 h-6" />
          </div>
          <div>
            <h3 className="text-lg font-medium text-gray-900">Segurança</h3>
            <p className="text-gray-500 text-sm mt-1">Logs de acesso e permissões.</p>
            <button className="mt-3 text-blue-600 text-sm font-medium hover:underline">Ver Logs</button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Settings;
