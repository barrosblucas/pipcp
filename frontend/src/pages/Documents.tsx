import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { Upload, FileText, Search } from 'lucide-react';

interface DocumentFile {
  id: string;
  filename: string;
  doc_type: string;
  created_at: string;
  has_ocr: boolean;
}

const Documents = () => {
  const [documents, setDocuments] = useState<DocumentFile[]>([]);
  const [uploading, setUploading] = useState(false);

  useEffect(() => {
    fetchDocuments();
  }, []);

  const fetchDocuments = async () => {
    try {
      const response = await api.get('/documents/');
      setDocuments(response.data);
    } catch (error) {
      console.error('Failed to fetch documents:', error);
    }
  };

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    if (!e.target.files?.length) return;

    const file = e.target.files[0];
    const formData = new FormData();
    formData.append('file', file);
    formData.append('doc_type', 'HISTORICO'); // Default for now

    setUploading(true);
    try {
      const response = await api.post('/documents/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      console.log('Upload success:', response.data);
      // Add to list or refresh
      setDocuments(prev => [...prev, response.data]);
    } catch (error) {
      console.error('Upload failed:', error);
      alert('Erro ao enviar arquivo.');
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold text-gray-800">Gestão de Documentos</h2>
        <div className="relative">
          <input
            type="file"
            id="file-upload"
            className="hidden"
            onChange={handleFileUpload}
            accept=".pdf,.docx"
          />
          <label
            htmlFor="file-upload"
            className={`flex items-center px-4 py-2 bg-blue-600 text-white rounded-lg cursor-pointer hover:bg-blue-700 transition-colors ${uploading ? 'opacity-50 cursor-not-allowed' : ''}`}
          >
            <Upload className="w-5 h-5 mr-2" />
            {uploading ? 'Enviando...' : 'Importar Documento'}
          </label>
        </div>
      </div>

      <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
        <div className="p-4 border-b border-gray-100 bg-gray-50 flex items-center">
          <Search className="w-5 h-5 text-gray-400 mr-2" />
          <input 
            type="text" 
            placeholder="Filtrar documentos..." 
            className="bg-transparent border-none outline-none text-sm w-full"
          />
        </div>
        
        {documents.length === 0 ? (
          <div className="p-8 text-center text-gray-500">
            Nenhum documento importado recentemente.
          </div>
        ) : (
          <ul className="divide-y divide-gray-100">
            {documents.map((doc) => (
              <li key={doc.id} className="p-4 hover:bg-gray-50 transition-colors flex items-center justify-between">
                <div className="flex items-center">
                  <div className="p-2 bg-blue-50 text-blue-600 rounded-lg mr-4">
                    <FileText className="w-6 h-6" />
                  </div>
                  <div>
                    <p className="font-medium text-gray-900">{doc.filename}</p>
                    <p className="text-xs text-gray-500">
                      {new Date(doc.created_at).toLocaleDateString()} • {doc.doc_type} • {doc.has_ocr ? 'Indexado' : 'Pendente'}
                    </p>
                  </div>
                </div>
                <button className="text-sm text-blue-600 hover:underline">Ver Detalhes</button>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
};

export default Documents;
