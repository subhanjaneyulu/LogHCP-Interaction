import InteractionForm from "../components/InteractionForm";
import ChatAssistant from "../components/ChatAssistant";
import "./Home.css";

const Home = () => {
  return (
    <div className="home-container">

      <div className="left-panel">
        <h1 className="text-2xl font-bold text-slate-800 py-4">Log HCP Interaction</h1>
        <InteractionForm />
      </div>

      <div className="right-panel">
        <ChatAssistant />
      </div>

    </div>
  );
};

export default Home;