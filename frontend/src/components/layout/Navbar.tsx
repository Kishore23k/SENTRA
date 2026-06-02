export function Navbar() {
  return (
    <header className="bg-white border-b border-gray-200 sticky top-0 z-20">
      <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
        <div className="flex-1" />
        <div className="flex items-center gap-4">
          <button className="p-2 hover:bg-gray-100 rounded-lg">👤</button>
        </div>
      </div>
    </header>
  );
}
