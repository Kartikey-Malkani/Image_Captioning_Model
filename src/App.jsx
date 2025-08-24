
import React, { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [models, setModels] = useState([]);
  const [observers, setObservers] = useState([]);
  const [selectedModel, setSelectedModel] = useState("");
  const [selectedObserver, setSelectedObserver] = useState("");
  const [image, setImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [caption, setCaption] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("/models")
      .then((res) => res.json())
      .then((data) => {
        setModels(data.models);
        setSelectedModel(data.models[0] || "");
      });
    fetch("/observers")
      .then((res) => res.json())
      .then((data) => {
        setObservers(data.observers);
        setSelectedObserver(data.observers[0] || "");
      });
  }, []);

  const handleImageChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setImage(e.target.files[0]);
      setImagePreview(URL.createObjectURL(e.target.files[0]));
      setCaption("");
      setError("");
    }
  };

  const handleModelChange = (e) => {
    setSelectedModel(e.target.value);
    setCaption("");
    setError("");
  };

  const handleObserverChange = (e) => {
    setSelectedObserver(e.target.value);
    setCaption("");
    setError("");
  };

  const handleGenerate = async () => {
    if (!image || !selectedModel || !selectedObserver) return;
    setLoading(true);
    setError("");
    setCaption("");
    const formData = new FormData();
    formData.append("image", image);
    formData.append("model", selectedModel);
    formData.append("observer", selectedObserver);
    try {
      const res = await fetch("/caption", {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      if (res.ok) {
        setCaption(data.caption);
      } else {
        setError(data.error || "Failed to generate caption.");
      }
    } catch (err) {
      setError("Network error. Please try again.");
    }
    setLoading(false);
  };

  return (
    <div className="container">
      <h1>Elegant Image Caption Generator</h1>
      <div className="upload-section">
        <input type="file" accept="image/*" onChange={handleImageChange} />
        {imagePreview && (
          <div className="image-preview">
            <img src={imagePreview} alt="Preview" />
          </div>
        )}
      </div>
      <div className="model-section">
        <label htmlFor="model">Choose model:</label>
        <select id="model" value={selectedModel} onChange={handleModelChange}>
          {models.map((model) => (
            <option key={model} value={model}>
              {model.toUpperCase()}
            </option>
          ))}
        </select>
      </div>
      <div className="observer-section">
        <label htmlFor="observer">Choose observer:</label>
        <select id="observer" value={selectedObserver} onChange={handleObserverChange}>
          {observers.map((obs) => (
            <option key={obs} value={obs}>
              {obs.charAt(0).toUpperCase() + obs.slice(1)}
            </option>
          ))}
        </select>
        <button className="generate-btn" onClick={handleGenerate} disabled={!image || loading}>
          {loading ? "Generating..." : "Generate Caption"}
        </button>
      </div>
      {error && (
        <div className="error-section">
          <p style={{ color: "#d9534f", fontWeight: "bold" }}>{error}</p>
        </div>
      )}
      {caption && (
        <div className="caption-section">
          <h2>Caption:</h2>
          <p>{caption}</p>
        </div>
      )}
    </div>
  );
}

export default App;