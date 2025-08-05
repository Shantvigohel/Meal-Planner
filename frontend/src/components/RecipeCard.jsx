// src/components/RecipeCard.jsx
import React, { useState } from 'react';
import '../style/RecipeCard.css';

const RecipeCard = ({ recipe }) => {
  const [showModal, setShowModal] = useState(false);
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
            <button className="close-button" onClick={() => setShowModal(false)}><i class="fas fa-times"></i></button>
            <h2 className="modal-title">{recipe.name}</h2>
            <p><strong>Ingredients:</strong></p>
            <p>{recipe.ingredients}</p>
            <p><strong>Calories:</strong> {recipe.calories}</p>
            <p><strong>Protein:</strong> {recipe.protein}g</p>
            <p><strong>Steps:</strong></p>
            <p>{recipe.steps}</p>
          </div>
        </div>
      )}
    </>
  );
};

export default RecipeCard;
