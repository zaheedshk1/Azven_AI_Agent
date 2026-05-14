import React from 'react';

export const ClearanceOverlay = ({ items, scale = 1 }: { items: any[], scale?: number }) => {
    return (
        <div className="absolute inset-0 pointer-events-none">
            {items.map((item, idx) => {
                const clearance = item.metadata.required_clearance_mm || 600;
                const cScale = (clearance / 1000) * 100; // Symbolic scaling
                
                return (
                    <div 
                        key={`clearance-${idx}`}
                        className="absolute border border-dashed border-red-400 bg-red-400/5 rounded-full"
                        style={{
                            left: `${(item.geometry.x - cScale/2) * scale}px`,
                            top: `${(item.geometry.y - cScale/2) * scale}px`,
                            width: `${(item.geometry.width + cScale) * scale}px`,
                            height: `${(item.geometry.height + cScale) * scale}px`,
                        }}
                    >
                        <div className="absolute top-0 right-0 text-[8px] bg-red-100 text-red-600 px-1">
                            {clearance}mm Clearance
                        </div>
                    </div>
                );
            })}
        </div>
    );
};
