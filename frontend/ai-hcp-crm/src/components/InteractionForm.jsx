import {
  inputStyle,
  labelStyle,
  textAreaStyle,
  sectionTitle,
  cardStyle,
} from "../utils/styles";
import { Search, Plus } from "lucide-react";
import { useSelector } from "react-redux";
import { saveInteraction } from "../services/interactionService";


const InteractionForm = () => {
  const formData = useSelector((state) => state.interaction.formData);
  console.log("Redux FormData:", JSON.stringify(formData, null, 2));

  const handleSubmit = async () => {
    console.log("Submitting Form Data:");
    console.log(JSON.stringify(formData, null, 2));

    console.log("Submitting Payload");
    console.table(formData);

    console.log("Samples:", formData.samples_distributed);
    console.log("Materials:", formData.materials_shared);
    console.log("Topics:", formData.topics_discussed);
    console.log("Attendees:", formData.attendees);
    console.log("Followup:", formData.follow_up_actions);

    try {
      const response = await saveInteraction(formData);

      console.log("Saved Successfully:", response);

      alert("Interaction Logged Successfully!");
    } catch (error) {
      console.error("Full Error:", error);

      if (error.response) {
        console.log("Status:", error.response.status);
        console.log("Response:", error.response.data);
      }

    }
  };

  return (
    <div
      className={`${cardStyle} p-5 overflow-y-auto hide-scrollbar`}
      style={{ height: "calc(100vh - 150px)" }}
    >
      <h2 className={sectionTitle}>Interaction Details</h2>

      {/* HCP + Interaction Type */}

      <div className="grid grid-cols-2 gap-4">
        <div>
          <label className={labelStyle}>HCP Name</label>

          <input
            type="text"
            value={formData.hcp_name || ""}
            placeholder="Search or select HCP..."
            className={inputStyle}
            readOnly
          />
        </div>

        <div>
          <label className={labelStyle}>Interaction Type</label>

          <select
            value={formData.interaction_type || "Meeting"}
            className={inputStyle}
          >
            <option>Meeting</option>
            <option>Call</option>
            <option>Email</option>
            <option>Conference</option>
          </select>
        </div>
      </div>

      {/* Date + Time */}

      <div className="grid grid-cols-2 gap-4 mt-4">
        <div>
          <label className={labelStyle}>Date</label>

          <input
            type="date"
            value={formData.interaction_date || ""}
            className={inputStyle}
            readOnly
          />
        </div>
        <div>
          <label className={labelStyle}>Time</label>

          <input
            type="time"
            value={formData.interaction_time || ""}
            className={inputStyle}
            readOnly
          />
        </div>
      </div>

      {/* Attendees */}

      <div className="mt-4">
        <label className={labelStyle}>Attendees</label>

        <input
          type="text"
          value={(formData.attendees || []).join(", ")}
          placeholder="Enter names or search..."
          className={inputStyle}
          readOnly
        />
      </div>

      {/* Topics */}

      <div className="mt-4">
        <label className={labelStyle}>Topics Discussed</label>

        <textarea
          rows="4"
          value={(formData.topics_discussed || []).join(", ")}
          className={textAreaStyle}
          readOnly
        />
      </div>

      {/* Voice */}

      <button className="mt-3 text-[12px] text-sky-600 hover:text-sky-700">
        🎤 Summarize from Voice Note (Requires Consent)
      </button>

      {/* ---------------- Materials Shared ---------------- */}

      <div className="mt-6">
        <h3 className="mb-4 text-[14px] font-semibold text-slate-800">
          Materials Shared / Samples Distributed
        </h3>

        <div>
          <label className={labelStyle}>Materials Shared</label>

          <div className="flex gap-2">
            <input
              type="text"
              value={(formData.materials_shared || []).join(", ")}
              className={inputStyle}
              readOnly
            />

            <button
              type="button"
              className="flex h-9 items-center gap-1 whitespace-nowrap rounded-md border border-slate-300 px-4 text-[12px] text-slate-700 hover:bg-slate-50"
            >
              <Search size={13} />
              Search / Add
            </button>
          </div>
        </div>

        <div className="mt-4">
          <label className={labelStyle}>Samples Distributed</label>

          <button
            type="button"
            className="flex items-center gap-1 rounded-md border border-sky-500 px-4 py-2 text-[12px] text-sky-600 hover:bg-sky-50"
          >
            <Plus size={13} />
            Add Sample
          </button>
        </div>
      </div>

      {/* ---------------- Sentiment ---------------- */}

      <div className="mt-6">
        <label className={labelStyle}>
          Observed / Inferred HCP Sentiment
        </label>

        <div className="flex gap-8 pt-1">
          <label className="flex items-center gap-2 text-[12px] text-slate-700">
            <input
              type="radio"
              name="sentiment"
              className="accent-violet-600"
              checked={formData.sentiment?.toLowerCase() === "positive"}
              readOnly
            />
            😊 Positive
          </label>

          <label className="flex items-center gap-2 text-[12px] text-slate-700">
            <input
              type="radio"
              name="sentiment"
              className="accent-violet-600"
              checked={formData.sentiment?.toLowerCase() === "neutral"}
              readOnly
            />
            😐 Neutral
          </label>

          <label className="flex items-center gap-2 text-[12px] text-slate-700">
            <input
              type="radio"
              name="sentiment"
              className="accent-violet-600"
              checked={formData.sentiment?.toLowerCase() === "negative"}
              readOnly
            />
            🙁 Negative
          </label>
        </div>
      </div>

      {/* ---------------- Outcome ---------------- */}

      <div className="mt-6">
        <label className={labelStyle}>Outcome</label>

        <textarea
          rows="4"
          value={formData.outcome || ""}
          className={textAreaStyle}
          readOnly
        />
      </div>

      {/* ---------------- Follow-up Actions ---------------- */}

      <div className="mt-6">
        <label className={labelStyle}>Follow-up Actions</label>

        <textarea
          rows="3"
          value={(formData.follow_up_actions || []).join("\n")}
          className={textAreaStyle}
          readOnly
        />
      </div>

      {/* ---------------- AI Suggested Follow-up ---------------- */}

      <div className="mt-6">
        <label className={labelStyle}>AI Suggested Follow-up</label>

        <div className="rounded-md border border-slate-200 bg-slate-50 p-3">
          <ul className="list-disc space-y-2 pl-5 text-[12px] text-slate-600">
            {(formData.ai_suggested_followups || []).length > 0 ? (
              formData.ai_suggested_followups.map((item, index) => (
                <li key={index}>{item}</li>
              ))
            ) : (
              <li>No AI suggestions available.</li>
            )}
          </ul>
        </div>
      </div>

      {/* ---------------- Discussion Summary ---------------- */}

      <div className="mt-6">
        <label className={labelStyle}>Discussion Summary</label>

        <textarea
          rows="4"
          value={formData.discussion_summary || ""}
          className={textAreaStyle}
          readOnly
        />
      </div>

      {/* ---------------- Buttons ---------------- */}

      <div className="mt-8 flex justify-end gap-3">
        <button
          type="button"
          className="rounded-md border border-slate-300 px-5 py-2 text-[12px] hover:bg-slate-100"
        >
          Cancel
        </button>

        <button
          type="button"
          onClick={handleSubmit}
          className="rounded-md bg-sky-600 px-6 py-2 text-[12px] font-medium text-white hover:bg-sky-700"
        >
          Log Interaction
        </button>
      </div>
    </div>
  );
};

export default InteractionForm;