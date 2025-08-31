import React from "react";

function App() {
  return (
    <div>
      <h1>AutoJob</h1>
      <button
        onClick={() =>
          fetch("http://autojob-backend:8000/jobs/refresh")
            .then(r => r.json())
            .then(console.log)
        }
      >
        חפש משרות
      </button>
    </div>
  );
}

export default App;
