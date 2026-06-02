import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'SENTRA - Employee Health Tracking',
  description: 'AI-powered employee wellness and sentiment analysis platform',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>
        {children}
      </body>
    </html>
  );
}
