// src/components/notification.jsx
import React, { useEffect } from "react";
import "../style/notification.css";

const Notification = ({ message, onClose }) => {
  useEffect(() => {
    const timer = setTimeout(() => {
      onClose();
    }, 4000);
    return () => clearTimeout(timer);
  }, [onClose]);

  return (
    <div className="notification">
      <span className="message">{message}</span>
    </div>
  );
};

export default Notification;
