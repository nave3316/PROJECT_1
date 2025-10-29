import React from 'react';

const languages = [
  { name: 'English', value: 'english' },
  { name: 'Tamil', value: 'tamil' },
  { name: 'Hindi', value: 'hindi' },
  { name: 'Spanish', value: 'spanish' },
  { name: 'French', value: 'french' },
  { name: 'German', value: 'german' },
  { name: 'Italian', value: 'italian' },
  { name: 'Portuguese', value: 'portuguese' },
  { name: 'Russian', value: 'russian' },
  { name: 'Japanese', value: 'japanese' },
  { name: 'Korean', value: 'korean' },
  { name: 'Chinese', value: 'chinese' },
  { name: 'Arabic', value: 'arabic' },
  { name: 'Bengali', value: 'bengali' },
  { name: 'Telugu', value: 'telugu' },
  { name: 'Marathi', value: 'marathi' },
  { name: 'Gujarati', value: 'gujarati' },
  { name: 'Kannada', value: 'kannada' },
  { name: 'Malayalam', value: 'malayalam' },
  { name: 'Punjabi', value: 'punjabi' },
  { name: 'Urdu', value: 'urdu' }
];

const LanguageSelector = ({ selectedLanguage, onLanguageChange, isLoading }) => {
  return (
    <div className="w-full">
      <label htmlFor="language-select" className="block text-sm font-medium text-gray-700 mb-2">
        Target Language
      </label>
      <select
        id="language-select"
        value={selectedLanguage}
        onChange={(e) => onLanguageChange(e.target.value)}
        disabled={isLoading}
        className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-primary-500 focus:border-primary-500 disabled:bg-gray-100 disabled:cursor-not-allowed"
      >
        {languages.map((language) => (
          <option key={language.value} value={language.value}>
            {language.name}
          </option>
        ))}
      </select>
    </div>
  );
};

export default LanguageSelector;
