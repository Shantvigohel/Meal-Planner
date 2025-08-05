// src/components/RecipeList.jsx
import React from 'react';
import RecipeCard from './RecipeCard';
import '../style/RecipeList.css';

const RecipeList = ({ recipes }) => {
  if (!recipes || recipes.length === 0) {
    return (
      <div className="empty-message-container">
        <p className="empty-message">
          No recipes to show. Start by selecting a nutritional target and amount.
        </p>
      </div>
    );
  }

  return (
    <div className="recipe-list-container">
      <h2 className="recipe-section-title">Recipe Suggestions</h2>
      <div className="recipe-card-grid">
        {recipes.map((recipe, index) => (
          <RecipeCard key={index} recipe={recipe} />
        ))}
      </div>
    </div>
  );
};

export default RecipeList;
