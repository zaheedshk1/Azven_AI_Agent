import React from 'react';

export const LightingOverlay = ({ lights, scale = 1 }: { lights: any[], scale?: number }) => {
    return (
        <div className="absolute inset-0 pointer-events-none overflow-hidden">
            {lights.map((light, idx) => (
                <div 
                    key={`light-${idx}`}
                    className="absolute rounded-full"
                    style={{
                        left: `${light.x * scale}px`,
                        top: `${light.y * scale}px`,
                        width: `${light.radius * 2 * scale}px`,
                        height: `${light.radius * 2 * scale}px`,
                        background: `radial-gradient(circle, ${light.color}44 0%, transparent 70%)`,
                        transform: 'translate(-50%, -50%)'
                    }}
                >
                    <div className="absolute top-1/2 left-1/2 w-1 h-1 bg-yellow-400 rounded-full -translate-x-1/2 -translate-y-1/2 shadow-[0_0_8px_white]"></div>
                </div>
            ))}
        </div>
    );
};
