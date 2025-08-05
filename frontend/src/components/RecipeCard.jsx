// src/components/RecipeCard.jsx
import React, { useState } from 'react';
import '../style/RecipeCard.css';

const RecipeCard = ({ recipe }) => {
  const [showModal, setShowModal] = useState(false);

  const formatSteps = (text) => {
    const sentences = text.split('.').map(s => s.trim()).filter(Boolean);
    const result = [];

    for (let i = 0; i < sentences.length; i += 2) {
      let step = sentences[i];
      if (sentences[i + 1]) step += '. ' + sentences[i + 1];
      result.push(step + '.');
    }

    return result;
  };

  return (
    <>
      <div className="recipe-card" onClick={() => setShowModal(true)}>
        <h3 className="recipe-name">{recipe.name}</h3>
        <p className="recipe-ingredients">{recipe.ingredients}</p>
        <div className="badge-container">
          <span className="badge">{recipe.calories} cal</span>
          <span className="badge">{recipe.protein}g protein</span>
        </div>
      </div>

      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <div className="modal-header">
              <h2 className="modal-title">{recipe.name}</h2>
              <button className="close-button" onClick={() => setShowModal(false)}><i className="fas fa-times"></i></button>
            </div>
            <p><strong>Ingredients:</strong></p>
            <p>{recipe.ingredients}</p>
            <p><strong>Calories:</strong> {recipe.calories}</p>
            <p><strong>Protein:</strong> {recipe.protein}g</p>
            <p><strong>Steps:</strong></p>
            {formatSteps(recipe.steps).map((line, index) => (
              <p key={index}>{line}</p>
            ))}
          </div>
        </div>
      )}
    </>
  );
};

export default RecipeCard;
