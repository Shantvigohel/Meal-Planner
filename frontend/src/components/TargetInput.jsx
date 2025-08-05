import React, { useState } from 'react';
import CustomDropdown from './CustomDropdown';
import Notification from './notification'; // ✅ Importing Notification
import '../style/TargetInput.css';

const TargetInput = ({ onSearch }) => {
  const [targetType, setTargetType] = useState('Calories');
  const [targetValue, setTargetValue] = useState('');
  const [notification, setNotification] = useState({ message: '', type: '' }); // ✅ Notification state

  const handleSearch = () => {
    if (targetValue && !isNaN(targetValue)) {
      onSearch(targetType, targetValue);
    } else {
      // ✅ Show error notification
      setNotification({ message: 'Please enter a valid number.', type: 'error' });
      setTimeout(() => setNotification({ message: '', type: '' }), 3000);
    }
  };

  const dropdownOptions = ['Calories', 'Protein'];

  return (
    <div className="target-input-container">
      <div className="input-box">
        <div className="input-group">
          <label>Choose Target</label>
          <CustomDropdown 
            value={targetType}
            onChange={setTargetType}
            options={dropdownOptions}
            placeholder="Select target type"
          />
        </div>
        <div className="input-group">
          <label>Target Value</label>
          <input
            type="text"
            value={targetValue}
            onChange={(e) => setTargetValue(e.target.value)}
            placeholder="Enter value (e.g., 200)"
          />
        </div>
        <button className="get_info" onClick={handleSearch}>Get Recipes</button>
      </div>

      {/* ✅ Show notification if needed */}
      {notification.message && (
        <Notification message={notification.message} type={notification.type} />
      )}
    </div>
  );
};

export default TargetInput;
