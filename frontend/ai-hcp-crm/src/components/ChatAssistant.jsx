import { useEffect, useRef, useState } from "react";
import { Bot, SendHorizontal } from "lucide-react";
import { useDispatch } from "react-redux";

import { cardStyle } from "../utils/styles";
import { setFormData } from "../redux/interactionSlice";
import { extractInteraction } from "../services/chatService";

const ChatAssistant = () => {
  const dispatch = useDispatch();

  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [messages, setMessages] = useState([]);

  const chatEndRef = useRef(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages]);

  const handleSend = async () => {
    if (!message.trim()) return;

    const userMessage = {
      sender: "user",
      text: message,
    };

    setMessages((prev) => [...prev, userMessage]);

    try {
      setLoading(true);

      const response = await extractInteraction(message);

      console.log("AI Response:", response);

      dispatch(setFormData(response.form_data));

      setMessages((prev) => [
        ...prev,
        {
          sender: "success",
          text:
            "Interaction logged successfully! The extracted details have been automatically populated into the form.",
        },
      ]);

      setMessage("");
    } catch (error) {
      console.error("AI Error:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className={`${cardStyle} flex h-full flex-col overflow-hidden`}>
      {/* Header */}

      <div className="border-b border-slate-200 px-4 py-4">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-full bg-sky-100">
            <Bot size={22} className="text-sky-600" />
          </div>

          <div>
            <h3 className="text-[18px] font-bold text-sky-700">
              AI Assistant
            </h3>

            <p className="text-[12px] text-slate-500">
              Log interaction details via chat
            </p>
          </div>
        </div>
      </div>

      {/* Chat Area */}

      <div className="flex-1 overflow-y-auto hide-scrollbar p-4 space-y-4">
        {messages.length === 0 && (
          <div className="rounded-lg border border-cyan-200 bg-cyan-50 p-4">
            <p className="text-[13px] font-medium text-slate-700">
              Log interaction details here
            </p>

            <p className="mt-2 text-[12px] leading-5 text-slate-500">
              e.g. "Met Dr. Smith, discussed Product X efficacy, positive
              sentiment, shared brochure."
            </p>
          </div>
        )}

        {messages.map((msg, index) => (
          <div
            key={index}
            className={`flex ${
              msg.sender === "user"
                ? "justify-end"
                : "justify-start"
            }`}
          >
            <div
              className={`max-w-[82%] rounded-lg px-4 py-3 text-[12px] leading-5 shadow-sm ${
                msg.sender === "user"
                  ? "bg-sky-600 text-white"
                  : msg.sender === "success"
                  ? "border border-green-200 bg-green-50 text-green-900"
                  : "bg-slate-100 text-slate-700"
              }`}
            >
              {msg.sender === "success" && (
                <div className="mb-2 flex items-center gap-2">
                  <span className="text-lg">✅</span>

                  <span className="font-semibold text-green-700">
                    Success
                  </span>
                </div>
              )}

              {msg.text}
            </div>
          </div>
        ))}

        <div ref={chatEndRef} />
      </div>

      {/* Bottom Input */}

      <div className="border-t border-slate-200 bg-white p-3">
        <div className="flex items-center overflow-hidden rounded-lg border border-slate-300 bg-white">
          <input
            type="text"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") {
                handleSend();
              }
            }}
            placeholder="Describe interaction..."
            className="h-10 flex-1 px-4 text-[13px] outline-none placeholder:text-slate-400"
          />

          <button
            type="button"
            onClick={handleSend}
            disabled={loading}
            className="flex h-10 w-12 items-center justify-center bg-sky-600 text-white transition hover:bg-sky-700 disabled:opacity-50"
          >
            {loading ? (
              <span className="text-xs">...</span>
            ) : (
              <SendHorizontal size={16} />
            )}
          </button>
        </div>
      </div>
    </div>
  );
};

export default ChatAssistant;
