import axios from "axios";
import "./App.css";
import { useState } from "react";
import type {
  ResolutionPlan,
  ActionItem,
} from "./types/resolution";

function App() {

  const [message, setMessage] = useState("");

  const [loading, setLoading] = useState(false);

  const [response, setResponse] =
    useState<ResolutionPlan | null>(null);

  const [error, setError] = useState("");

  const sendMessage = async () => {

    setLoading(true);

    setError("");

    try {

      const res = await axios.post<{response: ResolutionPlan}>(
        "http://127.0.0.1:8001/chat",
        {
          message,
        }
      );

      console.log("API Response:", res.data);

      setResponse(res.data.response);

    } catch (err) {

      console.error("Error sending message:", err);

      setError("Failed to analyze disruption.");

    } finally {

      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-zinc-950 text-white p-8">

      <h1 className="text-5xl font-bold mb-8">
        IROPS Copilot
      </h1>

      <textarea
        className="w-full h-40 p-4 rounded bg-zinc-800"
        placeholder="Describe disruption scenario..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />

      <button
        onClick={sendMessage}
        className="bg-blue-600 px-6 py-3 rounded mt-4 hover:bg-blue-700"
      >
        Analyze Disruption
      </button>

      {
        loading && (
          <div className="mt-6 text-yellow-400">
            Analyzing disruption...
          </div>
        )
      }

      {
        error && (
          <div className="mt-6 text-red-500">
            {error}
          </div>
        )
      }

      {
        response && (
          <div className="mt-10 bg-zinc-900 p-6 rounded-xl shadow-lg">

            <div className="mb-4">
              <span className="font-bold">
                Severity:
              </span>{" "}
              {response.severity}
            </div>

            <div className="mb-4">
              <span className="font-bold">
                Summary:
              </span>{" "}
              {response.summary}
            </div>

            <div className="mb-4">
              <span className="font-bold">
                Affected Passengers:
              </span>{" "}
              {response.affected_passengers}
            </div>

            <div className="mb-4">
              <span className="font-bold">
                Escalation:
              </span>{" "}
              {response.escalation_level}
            </div>

            <div className="mb-4">
              <span className="font-bold">
                Compensation Required:
              </span>{" "}
              {response.compensation_required
                ? "Yes"
                : "No"}
            </div>

            <div className="mt-6">

              <h2 className="text-2xl font-bold mb-3">
                Recommended Actions
              </h2>

              {
                response.recommended_actions?.length ? (

                  response.recommended_actions.map(
                    (
                      item: ActionItem,
                      index: number
                    ) => (

                      <div
                        key={index}
                        className="bg-zinc-800 p-4 rounded mb-3"
                      >

                        <div className="font-bold text-blue-400">
                          {item.priority}
                        </div>

                        <div>
                          {item.action}
                        </div>

                      </div>
                    )
                  )

                ) : (

                  <div className="text-zinc-400">
                    No recommendations available.
                  </div>
                )
              }

            </div>

          </div>
        )
      }

    </div>
  );
}

export default App;