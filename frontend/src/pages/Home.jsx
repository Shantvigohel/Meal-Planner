import React, { useState } from 'react';
import TargetInput from '../components/TargetInput';
import RecipeList from '../components/RecipeList';
import Notification from '../components/notification';
import '../style/Home.css';

const Home = () => {
  const [recipes, setRecipes] = useState([]);
  const [notification, setNotification] = useState('');

  // Dynamically choose base URL
  const BASE_URL = window.location.hostname === 'localhost'
    ? import.meta.env.VITE_API_BASE_URL
    : import.meta.env.VITE_API_PROD_URL;

  const handleSearch = async (targetType, targetValue) => {
    setRecipes([]);
    setNotification('');

    if (!targetValue || isNaN(targetValue)) {
      setNotification('Please enter a valid number.');
      return;
    }

    const numericValue = parseFloat(targetValue);
    if (numericValue > 700) {
      setNotification('Please enter a value less than or equal to 700 for better results.');
      return;
    }

    try {
      const response = await fetch(`${BASE_URL}/predict`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          feature: targetType.toLowerCase(),
          value: numericValue,
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to fetch recipes');
      }

      const data = await response.json();
      setRecipes(data);
    } catch (err) {
      setNotification(err.message || 'Something went wrong');
    }
  };

  return (
    <div className="home-container">
      <h1 className="app-title">Meal Planner</h1>

      {notification && (
        <Notification message={notification} onClose={() => setNotification('')} />
      )}

      <TargetInput onSearch={handleSearch} />
      <RecipeList recipes={recipes} />
    </div>
  );
};

export default Home;
