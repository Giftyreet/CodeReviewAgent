import { useState } from "react";
import axios from "axios";

function App() {
  const [language, setLanguage] = useState("java");
  const [code, setCode] = useState("");
  const [review, setReview] = useState("");
  const [loading, setLoading] = useState(false);

  const handleReview = async () => {
    try {
      setLoading(true);

      const response = await axios.post(
        "https://ubiquitous-train-pjg5jp57p7r9f6rw5-8000.app.github.dev/review",
        {
          language,
          code,
        }
      );

      setReview(response.data.review);
    } catch (error) {
      console.error(error);
      setReview("Error connecting to backend.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        maxWidth: "1000px",
        margin: "auto",
        padding: "20px",
      }}
    >
      <h1>AI Code Reviewer</h1>

      <select
        value={language}
        onChange={(e) => setLanguage(e.target.value)}
      >
        <option value="java">Java</option>
        <option value="python">Python</option>
        <option value="javascript">JavaScript</option>
      </select>

      <br />
      <br />

      <textarea
        rows="18"
        cols="100"
        value={code}
        onChange={(e) => setCode(e.target.value)}
        placeholder="Paste your code here..."
      />

      <br />
      <br />

      <button onClick={handleReview}>
        {loading ? "Reviewing..." : "Review Code"}
      </button>

      <hr />

      <h2>Review Result</h2>

      <pre
        style={{
          whiteSpace: "pre-wrap",
          background: "#f4f4f4",
          padding: "15px",
          borderRadius: "8px",
        }}
      >
        {review}
      </pre>
    </div>
  );
}

export default App;