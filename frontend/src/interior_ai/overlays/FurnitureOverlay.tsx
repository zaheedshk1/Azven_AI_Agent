import React from 'react';

export const FurnitureOverlay = ({ items, scale = 1 }: { items: any[], scale?: number }) => {
    return (
        <div className="absolute inset-0 pointer-events-none">
            {items.map((item, idx) => (
                <div 
                    key={item.element_id || idx}
                    className="absolute border-2 border-indigo-500 bg-indigo-500/10 rounded flex items-center justify-center text-[10px] text-indigo-700 font-bold"
                    style={{
                        left: `${item.geometry.x * scale}px`,
                        top: `${item.geometry.y * scale}px`,
                        width: `${item.geometry.width * scale}px`,
                        height: `${item.geometry.height * scale}px`,
                        transform: `rotate(${item.geometry.rotation || 0}deg)`
                    }}
                >
                    {item.category}
                </div>
            ))}
        </div>
    );
};
