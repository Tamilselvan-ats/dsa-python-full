import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { Layout } from "./components/Layout";
import { DashboardPage } from "./pages/DashboardPage";
import { PythonAcademyPage } from "./pages/PythonAcademyPage";
import { DSAAcademyPage } from "./pages/DSAAcademyPage";
import { ModuleDetailPage } from "./pages/ModuleDetailPage";
import { TopicDetailPage } from "./pages/TopicDetailPage";
import { PlaygroundPage } from "./pages/PlaygroundPage";
import { PracticeArenaPage } from "./pages/PracticeArenaPage";
import { ProblemDetailPage } from "./pages/ProblemDetailPage";
import { RevisionCentrePage } from "./pages/RevisionCentrePage";
import { AITutorPage } from "./pages/AITutorPage";
import { CareerPrepPage } from "./pages/CareerPrepPage";
import { AnalyticsPage } from "./pages/AnalyticsPage";
import { SettingsPage } from "./pages/SettingsPage";

export function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route index element={<DashboardPage />} />
          <Route path="/python" element={<PythonAcademyPage />} />
          <Route path="/dsa" element={<DSAAcademyPage />} />
          <Route path="/modules/:slug" element={<ModuleDetailPage />} />
          <Route path="/topics/:slug" element={<TopicDetailPage />} />
          <Route path="/playground" element={<PlaygroundPage />} />
          <Route path="/practice" element={<PracticeArenaPage />} />
          <Route path="/practice/:slug" element={<ProblemDetailPage />} />
          <Route path="/revision" element={<RevisionCentrePage />} />
          <Route path="/tutor" element={<AITutorPage />} />
          <Route path="/career" element={<CareerPrepPage />} />
          <Route path="/analytics" element={<AnalyticsPage />} />
          <Route path="/settings" element={<SettingsPage />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
