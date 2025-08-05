import React, { useState } from 'react';
import CustomDropdown from './CustomDropdown';
import Notification from './notification'; 
import '../style/TargetInput.css';

const TargetInput = ({ onSearch }) => {
  const [targetType, setTargetType] = useState('Calories');
  const [targetValue, setTargetValue] = useState('');
  const [notification, setNotification] = useState({ message: '', type: '' }); 

  const handleSearch = () => {
      const value = parseFloat(targetValue);

      if (!targetValue || isNaN(value)) {
        setNotification({ message: 'Please enter a valid number.', type: 'error' });
        setTimeout(() => setNotification({ message: '', type: '' }), 3000);
        return;
      }

      // Custom validation based on targetType
      if (
        (targetType === 'Calories' && (value < 1 || value > 700)) ||
        (targetType === 'Protein' && (value < 1 || value > 70))
      ) {
        setNotification({
          message:
            targetType === 'Calories'
              ? 'Calories should be between 1 and 700.'
              : 'Protein should be between 1 and 70.',
          type: 'error',
        });
        setTimeout(() => setNotification({ message: '', type: '' }), 3000);
        return;
      }

      // Pass valid value to Home
      onSearch(targetType, value);
    };


  const dropdownOptions = ['Calories', 'Protein'];

  return (
    <div className="target-input-container">
      <div className="input-box">
        <div className="input-group">
          <label>Nutritional Target</label>
          <CustomDropdown 
            value={targetType}
            onChange={setTargetType}
            options={dropdownOptions}
            placeholder="Select target type"
          />
        </div>
        <div className="input-group">
          <label>Target Amount</label>
          <input
            type="text"
            value={targetValue}
            onChange={(e) => setTargetValue(e.target.value)}
            placeholder={
            targetType === 'Calories'
            ? 'Enter value (1–700)'
            : 'Enter value (1–70)'
            }
          />

        </div>
        <button className="get_info" onClick={handleSearch}>Get Recipes</button>
      </div>

      {notification.message && (
        <Notification message={notification.message} type={notification.type} />
      )}
    </div>
  );
};

export default TargetInput;
