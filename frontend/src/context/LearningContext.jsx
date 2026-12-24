import { createContext, useContext, useEffect, useMemo, useState } from 'react';
import { initialActivity, initialCourses, initialLearner } from '../data/mockData.js';

const STORAGE_KEY = 'skillpath-demo-state';
const LearningContext = createContext(null);

function loadState() {
  try {
    const saved = window.localStorage.getItem(STORAGE_KEY);
    if (saved) {
      const parsed = JSON.parse(saved);
      if (parsed && typeof parsed === 'object') {
        const savedCourses = Array.isArray(parsed.courses) ? parsed.courses : [];
        const savedCoursesById = new Map(savedCourses.filter((course) => course?.id).map((course) => [course.id, course]));
        const initialCourseIds = new Set(initialCourses.map((course) => course.id));
        const courses = initialCourses.map((course) => ({
          ...course,
          ...savedCoursesById.get(course.id),
          role: savedCoursesById.get(course.id)?.role || course.role,
        }));
        const savedOnlyCourses = savedCourses.filter((course) => course?.id && !initialCourseIds.has(course.id));
        return {
          user: parsed.user || null,
          learner: { ...initialLearner, ...(parsed.learner || {}) },
          courses: [...courses, ...savedOnlyCourses],
          activity: Array.isArray(parsed.activity) ? parsed.activity : initialActivity,
        };
      }
    }
  } catch (error) {
    console.warn('Could not load saved demo data.', error);
  }
  return { user: null, learner: initialLearner, courses: initialCourses, activity: initialActivity };
}

export function LearningProvider({ children }) {
  const [state, setState] = useState(loadState);

  useEffect(() => {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (error) {
      console.warn('Could not save demo data.', error);
    }
  }, [state]);

  const value = useMemo(() => ({
    ...state,
    login: (email, name) => setState((current) => ({
      ...current,
      user: { email, name: name || current.learner.name, role: 'learner' },
      learner: { ...current.learner, email },
    })),
    register: (name, email) => setState((current) => ({
      ...current,
      user: { email, name, role: 'learner' },
      learner: { ...initialLearner, name, email },
      courses: initialCourses,
      activity: initialActivity,
    })),
    logout: () => setState((current) => ({ ...current, user: null })),
    updateLearner: (updates) => setState((current) => ({
      ...current,
      learner: { ...current.learner, ...updates },
    })),
    updateCourseStatus: (courseId, status) => setState((current) => {
      const course = current.courses.find((item) => item.id === courseId);
      if (!course) return current;
      const courses = current.courses.map((item) => item.id === courseId
        ? { ...item, status, score: status === 'completed' ? (item.score ?? 85) : item.score }
        : item);
      const activity = [{
        id: `a-${Date.now()}`,
        title: status === 'completed' ? `Completed ${course.title}` : `Started ${course.title}`,
        detail: status === 'completed' ? `Assessment score: ${course.score ?? 85}%` : 'Course in progress',
        time: 'Just now',
      }, ...current.activity].slice(0, 5);
      const learner = status === 'completed' && !current.learner.skills.includes(course.skill)
        ? { ...current.learner, skills: [...current.learner.skills, course.skill] }
        : current.learner;
      return { ...current, learner, courses, activity };
    }),
  }), [state]);

  return <LearningContext.Provider value={value}>{children}</LearningContext.Provider>;
}

export function useLearning() {
  const context = useContext(LearningContext);
  if (!context) throw new Error('useLearning must be used within a LearningProvider.');
  return context;
}
