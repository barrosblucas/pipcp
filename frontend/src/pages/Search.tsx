import React, { useState } from 'react';
import { Search as SearchIcon, FileText } from 'lucide-react';

const Search: React.FC = () => {
  const [query, setQuery] = useState('');
  
  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    // TODO: Implement search logic
    console.log('Searching for:', query);
  };

  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-bold text-gray-800">Busca Inteligente</h2>
      
      <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <form onSubmit={handleSearch} className="flex gap-4">
          <div className="flex-1 relative">
            <SearchIcon className="absolute left-3 top-3 text-gray-400 w-5 h-5" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Busque por objetos, itens, ou conteúdo de documentos..."
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
            />
          </div>
          <button type="submit" className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition-colors">
            Buscar
          </button>
        </form>
      </div>

      <div className="text-center py-12 text-gray-500">
        <SearchIcon className="w-12 h-12 mx-auto mb-4 opacity-20" />
        <p>Digite algo acima para começar a buscar em toda a base de documentos.</p>
      </div>
    </div>
  );
};

export default Search;
