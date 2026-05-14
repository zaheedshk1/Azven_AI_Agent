/**
 * Hooks for Design Studio UI events to trigger AI bridge updates.
 */
export class DesignEventHooks {
    constructor(bridge) {
        this.bridge = bridge;
    }

    onWallMoved(wallId, newCoords) {
        this.bridge.sendEvent('WALL_MOVE', { wall_id: wallId, geometry: newCoords });
    }

    onRoomEdited(roomId, newProps) {
        this.bridge.sendEvent('ROOM_EDIT', { room_id: roomId, properties: newProps });
    }

    onOpeningUpdated(openingId, newType) {
        this.bridge.sendEvent('OPENING_UPDATE', { opening_id: openingId, type: newType });
    }

    onFloorplanUploaded(fileInfo, geometry) {
        this.bridge.sendEvent('FLOORPLAN_UPLOAD', { file_info: fileInfo, geometry: geometry });
    }
}
