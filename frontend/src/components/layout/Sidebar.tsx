import Link from 'next/link';
import { BarChart3, Users, TrendingUp, AlertCircle, Menu } from 'lucide-react';
import { useState } from 'react';

export function Sidebar() {
  const [open, setOpen] = useState(true);

  const menuItems = [
    { href: '/dashboard', label: 'Dashboard', icon: <BarChart3 className="w-5 h-5" /> },
    { href: '/employees', label: 'Employees', icon: <Users className="w-5 h-5" /> },
    { href: '/surveys', label: 'Surveys', icon: <TrendingUp className="w-5 h-5" /> },
    { href: '/analytics', label: 'Analytics', icon: <BarChart3 className="w-5 h-5" /> },
  ];

  return (
    <>
      <button
        onClick={() => setOpen(!open)}
        className="lg:hidden fixed top-4 left-4 p-2 bg-blue-600 text-white rounded z-40"
      >
        <Menu className="w-5 h-5" />
      </button>

      <aside className={`${open ? 'translate-x-0' : '-translate-x-full'} fixed left-0 top-0 w-64 h-screen bg-gray-900 text-white transition-transform lg:relative lg:translate-x-0 z-30`}>
        <div className="p-6 border-b border-gray-800">
          <h2 className="text-xl font-bold">SENTRA</h2>
        </div>

        <nav className="p-4">
          {menuItems.map(item => (
            <Link key={item.href} href={item.href}>
              <div className="flex items-center gap-3 px-4 py-3 rounded-lg hover:bg-gray-800 transition">
                {item.icon}
                <span>{item.label}</span>
              </div>
            </Link>
          ))}
        </nav>
      </aside>
    </>
  );
}
