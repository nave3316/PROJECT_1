import React from 'react';

const TextDisplay = ({ extractedText, translatedText, isLoading }) => {
  const copyToClipboard = (text, type) => {
    navigator.clipboard.writeText(text).then(() => {
      // You could add a toast notification here
      console.log(`${type} copied to clipboard`);
    });
  };

  const downloadText = (text, filename) => {
    const element = document.createElement('a');
    const file = new Blob([text], { type: 'text/plain' });
    element.href = URL.createObjectURL(file);
    element.download = filename;
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
      {/* Extracted Text */}
      <div className="space-y-3">
        <div className="flex items-center justify-between">
          <h3 className="text-lg font-semibold text-gray-900">Extracted Text</h3>
          {extractedText && (
            <div className="flex space-x-2">
              <button
                onClick={() => copyToClipboard(extractedText, 'Extracted text')}
                className="px-3 py-1 text-xs bg-gray-100 hover:bg-gray-200 rounded-md transition-colors"
              >
                Copy
              </button>
              <button
                onClick={() => downloadText(extractedText, 'extracted_text.txt')}
                className="px-3 py-1 text-xs bg-gray-100 hover:bg-gray-200 rounded-md transition-colors"
              >
                Download
              </button>
            </div>
          )}
        </div>
        <div className="bg-gray-50 border border-gray-200 rounded-lg p-4 h-64 overflow-y-auto">
          {isLoading ? (
            <div className="flex items-center justify-center h-full">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
            </div>
          ) : extractedText ? (
            <p className="text-sm text-gray-700 whitespace-pre-wrap">{extractedText}</p>
          ) : (
            <p className="text-sm text-gray-500 italic">No text extracted yet</p>
          )}
        </div>
      </div>

      {/* Translated Text */}
      <div className="space-y-3">
        <div className="flex items-center justify-between">
          <h3 className="text-lg font-semibold text-gray-900">Translated Text</h3>
          {translatedText && (
            <div className="flex space-x-2">
              <button
                onClick={() => copyToClipboard(translatedText, 'Translated text')}
                className="px-3 py-1 text-xs bg-gray-100 hover:bg-gray-200 rounded-md transition-colors"
              >
                Copy
              </button>
              <button
                onClick={() => downloadText(translatedText, 'translated_text.txt')}
                className="px-3 py-1 text-xs bg-gray-100 hover:bg-gray-200 rounded-md transition-colors"
              >
                Download
              </button>
            </div>
          )}
        </div>
        <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 h-64 overflow-y-auto">
          {isLoading ? (
            <div className="flex items-center justify-center h-full">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
            </div>
          ) : translatedText ? (
            <p className="text-sm text-gray-700 whitespace-pre-wrap">{translatedText}</p>
          ) : (
            <p className="text-sm text-gray-500 italic">No translation available yet</p>
          )}
        </div>
      </div>
    </div>
  );
};

export default TextDisplay;
