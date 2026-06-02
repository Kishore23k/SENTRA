'use client';

import Link from 'next/link';
import { BarChart3, Users, TrendingUp, AlertCircle } from 'lucide-react';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <nav className="max-w-7xl mx-auto px-4 py-6 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <BarChart3 className="w-8 h-8 text-blue-600" />
            <h1 className="text-2xl font-bold text-gray-900">SENTRA</h1>
          </div>
          <div className="flex gap-4">
            <Link href="/dashboard" className="px-4 py-2 text-blue-600 hover:text-blue-700">
              Dashboard
            </Link>
            <Link href="/employees" className="px-4 py-2 text-gray-600 hover:text-gray-700">
              Employees
            </Link>
            <Link href="/analytics" className="px-4 py-2 text-gray-600 hover:text-gray-700">
              Analytics
            </Link>
          </div>
        </nav>
      </header>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 py-16 text-center">
        <h2 className="text-5xl font-bold text-gray-900 mb-6">
          AI-Powered Employee Health Tracking
        </h2>
        <p className="text-xl text-gray-600 mb-8">
          Monitor employee wellbeing with advanced sentiment analysis and emotion recognition
        </p>
        <Link href="/dashboard">
          <button className="btn btn-primary text-lg px-8 py-3">
            Enter Dashboard
          </button>
        </Link>
      </section>

      {/* Features */}
      <section className="max-w-7xl mx-auto px-4 py-16">
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="card text-center">
            <TrendingUp className="w-12 h-12 text-blue-600 mx-auto mb-4" />
            <h3 className="font-bold text-lg mb-2">Real-time Analytics</h3>
            <p className="text-gray-600">Monitor sentiment and emotions in real-time</p>
          </div>
          <div className="card text-center">
            <Users className="w-12 h-12 text-green-600 mx-auto mb-4" />
            <h3 className="font-bold text-lg mb-2">Employee Management</h3>
            <p className="text-gray-600">Track employee health scores and risk levels</p>
          </div>
          <div className="card text-center">
            <AlertCircle className="w-12 h-12 text-red-600 mx-auto mb-4" />
            <h3 className="font-bold text-lg mb-2">Smart Alerts</h3>
            <p className="text-gray-600">Automatic alerts for at-risk employees</p>
          </div>
          <div className="card text-center">
            <BarChart3 className="w-12 h-12 text-purple-600 mx-auto mb-4" />
            <h3 className="font-bold text-lg mb-2">Department Insights</h3>
            <p className="text-gray-600">Aggregate metrics by team and department</p>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white text-center py-8 mt-16">
        <p>&copy; 2024 SENTRA. Employee Wellness Platform.</p>
      </footer>
    </div>
  );
}
